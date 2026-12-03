#!/usr/bin/env python3
"""Build a local visual comparison board from already captured screenshots."""
import argparse
import base64
import html
import json
from pathlib import Path

ROLES = {"anchor", "reference", "baseline", "candidate", "target", "final"}
MIME = {".png": "image/png", ".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".webp": "image/webp"}
MAX_BYTES = 20 * 1024 * 1024


def image_uri(path):
    if path.suffix.lower() not in MIME:
        raise ValueError(f"Unsupported image type: {path.name}")
    if not path.is_file() or not 0 < path.stat().st_size <= MAX_BYTES:
        raise ValueError(f"Missing, empty or oversized image: {path}")
    data = path.read_bytes()
    ext = path.suffix.lower()
    valid = (
        (ext == ".png" and data.startswith(b"\x89PNG\r\n\x1a\n"))
        or (ext in {".jpg", ".jpeg"} and data.startswith(b"\xff\xd8\xff"))
        or (ext == ".webp" and data[:4] == b"RIFF" and data[8:12] == b"WEBP")
    )
    if not valid:
        raise ValueError(f"Invalid image signature: {path}")
    return f"data:{MIME[ext]};base64,{base64.b64encode(data).decode('ascii')}"


def build_board(manifest, output):
    root = manifest.resolve().parent
    obj = json.loads(manifest.read_text(encoding="utf-8"))
    if not isinstance(obj, dict) or not isinstance(obj.get("items"), list):
        raise ValueError("Expected an object with an items array")
    items = obj["items"]
    if not 1 <= len(items) <= 30:
        raise ValueError("Expected 1–30 images per board")
    esc = lambda x: html.escape(str(x), quote=True)
    title = esc(obj.get("title", "Visual comparison"))
    blocks = []
    total = 0
    for item in items:
        if not isinstance(item, dict) or item.get("role") not in ROLES:
            raise ValueError("Each item must have a supported role")
        if not isinstance(item.get("path"), str) or not item["path"].strip():
            raise ValueError("Each item must specify a local image path")
        path = (root / item["path"]).resolve()
        if not path.is_relative_to(root):
            raise ValueError("Images must be within the manifest directory")
        uri = image_uri(path)
        total += len(uri)
        if total > 80 * 1024 * 1024:
            raise ValueError("Board too large; split into smaller boards")
        label = esc(item.get("label", path.name))
        blocks.append(
            f'<figure><figcaption><b>{esc(item["role"])}</b> · {label}</figcaption>'
            f'<a href="{uri}" target="_blank" rel="noopener"><img src="{uri}" alt="{label}"></a>'
            f'<p>{esc(item.get("source", ""))}</p><p>{esc(item.get("notes", ""))}</p></figure>'
        )
    page = (
        '<!doctype html><html lang="en"><meta charset="utf-8">'
        '<meta name="viewport" content="width=device-width,initial-scale=1">'
        f'<title>{title}</title>'
        '<style>body{font:15px/1.5 system-ui,sans-serif;margin:24px;color:#222;background:#fff}'
        'main{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(360px,100%),1fr));gap:20px}'
        'figure{margin:0;min-width:0}figcaption{padding:8px 0}img{width:100%;height:auto;display:block;'
        'border:1px solid #bbb;box-sizing:border-box}p{overflow-wrap:anywhere;margin:6px 0}'
        'small{display:block;margin-bottom:18px}a:focus-visible{outline:3px solid #005fcc}</style>'
        f'<h1>{title}</h1><small>Local evidence board. Open original image files at full size for detail. '
        'Contains embedded images; do not publish without permission.</small><main>'
        + "".join(blocks) + "</main></html>"
    )
    if output.resolve() == manifest.resolve() or output.suffix.lower() != ".html":
        raise ValueError("Output must be a separate .html file")
    output.write_text(page, encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    try:
        build_board(args.manifest, args.output)
    except (OSError, ValueError, TypeError) as exc:
        parser.error(str(exc))
    print(f"Wrote {args.output}")


if __name__ == "__main__":
    main()
