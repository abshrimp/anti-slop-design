# Anti-Slop Design

AIが生成しがちな画一的なデザインを抑え、用途に適したUIを設計・実装・改善・監査するための [Agent Skill](https://agentskills.io/) です。

[English](README.md) · [SKILL.md](SKILL.md) · [更新履歴](CHANGELOG.md) · [MIT License](LICENSE)

特定の見た目を推奨・禁止するテンプレートではありません。製品の目的、情報階層、視覚的な一貫性、使いやすさ、実装品質を重視します。

## v2.0の変更点

装飾を削っただけの無個性なミニマルデザインも改善対象とします。大規模な新規UI・再設計では、実在する参考画面の確認、構図の異なる案の比較、設計方針の確定、実画面の批評、最終修正後の再検証を求めます。インストールページや単機能ツールを一般的な宣伝サイトと区別します。

## 特徴

- 製品に合ったデザイン方針とデザインシステムの策定
- 過剰なカード、グラデーション、装飾や定型的な構図などのアンチパターン検出
- サイトの用途に応じた情報密度、配色、タイポグラフィ、操作設計
- レスポンシブ対応、アクセシビリティ、モーション、画像、文章の品質管理
- G0〜G6の設計・検証ゲートと、画面全体のアンチパターン診断
- 大規模変更では2回のレビュー、利用可能な場合は独立レビューも実施
- 外部依存のない単一のスキルファイル

## インストール

Claude Code:

```sh
git clone https://github.com/abshrimp/anti-slop-design.git ~/.claude/skills/anti-slop-design
```

Codex:

```sh
git clone https://github.com/abshrimp/anti-slop-design.git ~/.agents/skills/anti-slop-design
```

プロジェクト単位では、それぞれ `.claude/skills/anti-slop-design`、`.agents/skills/anti-slop-design` に配置してください。他のAgent Skills対応ツールでは、そのツールのスキル検索ディレクトリに配置します。

更新する場合は、インストール先で `git pull --ff-only` を実行してください。

## 使用例

| モード | 指示例 |
| --- | --- |
| BUILD | anti-slop-designを使用して、この製品に適したUIを実装してください。 |
| REFINE | anti-slop-designを使用して、機能やブランドを維持しながらUIを改善してください。 |
| AUDIT | anti-slop-designのAUDITモードで、コードを変更せずに問題点を報告してください。 |
| EXTRACT | anti-slop-designを使用して、参考画像から応用可能なデザイン原則を抽出してください。 |

## 注意事項

このスキルはエージェント向けの設計指針です。AI生成物の判定器ではなく、出力品質を保証するものでもありません。ブラウザやスクリーンショットなどの確認手段が利用できない場合は、未検証の範囲を明示するよう指示しています。v2の比較生成実験は未実施です。[EVALUATION.md](EVALUATION.md) に回帰ケースと比較手順を記載しています。

調査元は [SKILL.md](SKILL.md) の Research provenance に記載しています。外部スキルの原文、データセット、検出ツールは同梱していません。

本リポジトリ独自の内容は [MIT License](LICENSE) で公開されています。
