# Design Abstraction Model

Design Abstraction Model（DAM）は、デザインの目的・意味・構造・関係・表現・制約を、特定の媒体や実装形式から分離して記述し、人間・AI・解析器・生成器が共有できる中間表現を目指します。

## Experimental Engine

`exp/dam-v0.1-engine` では、研究中の DAM Core 候補を A4 一枚物で反証するための最小実験を行います。

目的は美しい生成物を作ることではなく、以下を検証することです。

- design state を renderer から分離できるか
- copy 変更による typography / reflow 依存を表現できるか
- visual prominence 変更で copy / asset を preserve できるか
- revision 前後の DAM diff を取得できるか
- hard constraint を検証できるか

実装は Python 標準ライブラリのみを使用し、SVG を確認用 renderer とします。

正規 Documentation は `docs/`、初期資料は `dam_docs/` に置きます。
