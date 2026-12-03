# Anti-Slop Design

実在する参考デザインを起点に、AI特有の画一的なUIを抑える [Agent Skill](https://agentskills.io/) です。

[English](README.md) · [SKILL.md](SKILL.md) · [更新履歴](CHANGELOG.md) · [評価方法](EVALUATION.md) · [MIT License](LICENSE)

## v3の変更

禁止事項を増やすのではなく、実際の視覚資料からデザインを決める方式に変更しました。参考画面を確認し、具体的な設計仕様に落とし込み、実装前に視覚的な完成イメージを確定します。実装後は参考画像・完成イメージ・最終画面を比較し、操作性と視覚的な完成度を別々に評価します。

SKILL.mdを短縮し、詳細資料は必要なときだけ読み込む構成です。スキルは1つで、必須の外部依存はありません。

## インストール

Claude Code:

```sh
git clone https://github.com/abshrimp/anti-slop-design.git ~/.claude/skills/anti-slop-design
```

Codex:

```sh
git clone https://github.com/abshrimp/anti-slop-design.git ~/.agents/skills/anti-slop-design
```

プロジェクト単位ではそれぞれ `.claude/skills/anti-slop-design`、`.agents/skills/anti-slop-design` に配置します。v3は追加資料を使用するため、リポジトリ全体を導入してください。更新はインストール先で `git pull --ff-only` を実行します。

## 使用例

「anti-slop-designを使用してください。実際の参考画面を確認し、視覚的な完成目標を決めてから実装してください。実装後は参考画像および完成目標と比較してください。」

BUILD、REFINE、AUDIT（監査のみ）、EXTRACT（設計仕様の抽出）に対応します。小規模な修正では既存デザインを維持します。

## 資料

- [参考デザインの探索・比較方法](references/visual-references.md)
- [具体的なデザイン仕様の抽出](references/visual-contract.md)
- [詳細な設計原則・アンチパターン](references/craft.md)
- [視覚レビュー](references/review.md)
- [調査・出典](references/research.md)
- [比較ボード生成スクリプト](scripts/board.py)（任意、Python 3.9以上、標準ライブラリのみ）

第三者のスクリーンショットは同梱していません。実行時に適切な参考画面を取得・閲覧します。画像閲覧やブラウザが利用できない場合、未検証であることを明示します。v3の比較生成実験は未実施です。AI生成物の判定器やデザイン品質の保証ではありません。

独自の内容は [MIT License](LICENSE) で公開されています。
