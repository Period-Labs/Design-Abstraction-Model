# Design Abstraction Model 初期監査

Status: Provisional  
Date: 2026-08-15

## 目的

既存の Design Abstraction Model（DAM）ドラフトと設計会話を監査し、現時点で保持すべき概念、再検証すべき仮説、今回追加された生成・媒体横断構想との関係を整理する。

本監査は既存ドラフトを確定仕様へ昇格させるものではない。今後の研究調査と実装検証の出発点を定める。

## 監査対象

- `dam_docs/README.md`
- `dam_docs/docs/specification.md`
- `dam_docs/docs/pattern-library.md`
- `dam_docs/docs/ai-mapping.md`
- `dam_docs/docs/roadmap.md`
- `dam_docs/chat(1).md`
- 2026-08-15 に追加検討された AI デザイン生成構想

`dam_docs/` は初期資料として保持し、正規 Documentation は `docs/` 直下へ再構成する。

## 現行 DAM の中心命題

現行ドラフトは、HTML/CSS の前段で「デザインに頻出する表現構造と関係」を扱うことを目的としている。

主要語彙は次のとおりである。

- Section: 文書上・意味上の大きな区切り
- Field: 視覚表現を適用する領域
- Struct: Prime と Affix の関係構造
- Prime: Struct 内の基準表現
- Affix: Prime に接続される表現
- Stack: Struct または要素の連続・反復関係
- Ornament: 本文情報ではなく視覚表現のための要素

このモデルは HTML 要素そのものを DAM と同一視せず、HTML/CSS を DAM から導出される実装の一つとして扱おうとしている。この分離は維持する価値が高い。

## 保持すべき設計資産

### 1. 実装非依存の中間表現という方向

DAM を HTML/CSS の命名規則に限定せず、デザイン上の意味・構造・関係を実装から分離する方針は、今回の媒体横断・生成構想と整合する。

### 2. Object ではなく Relationship を扱う視点

`image-caption`、`title-description` 等を個別コンポーネントではなく共通する関係として抽象化しようとした点は重要である。

### 3. 人間・AI・Compiler の共通中間表現

既存の AI Mapping / Analyzer / Linter / Refactor / Compiler 構想は、DAM を静的な分類法ではなく機械操作可能なモデルにする方向を既に含んでいる。

### 4. 実例を仕様検証に使う方針

Pattern Library / Test Corpus の発想は維持する。ただし「実例を先に集めればモデルが定まる」とは限らないため、今後は研究知見による理論的裏付けと併用する。

## 再検証が必要な概念

### Struct = 二項構造

現行 DAM では Struct を Prime + Affix の二項構造として強く定義している。しかし、デザインにおける関係は二項に限定されるとは限らない。

今後は少なくとも以下を研究知見と実例から検証する。

- 二項関係を primitive とする妥当性
- n 項関係や group / cluster との関係
- hierarchy / grouping / alignment / proximity 等との対応
- Prime / Affix が視覚的重要度、意味的重要度、reading order のどれを表すか

現時点では Struct / Prime / Affix を廃止せず provisional とする。

### Section / Field

意味的領域と視覚的領域を分離する発想は有用だが、既存の情報設計・Gestalt・layout segmentation 等の概念との対応を確認する必要がある。

### Stack

単なる反復、視覚的グルーピング、意味的リスト、レイアウトコンテナが混同されていないか再検証する。

### Ornament

semantic / non-semantic の二分だけでは、ブランド表現、情緒的意味、visual rhetoric、attention control 等を扱えない可能性がある。

## 現行 DAM の不足領域

既存 DAM は主に Web 実装と視覚構造から出発しているため、生成システムの中間表現としては次の領域が不足している。

- Purpose / Intent
- Audience / Context
- Message / Content requirement
- Semantic role
- Information hierarchy
- Art direction / taste / tone
- Typography
- Color
- Visual treatment
- Composition constraints
- Evaluation / critique
- Production constraints
- Medium-specific behavior
- 状態の保持、ロック、局所変更
- 変更理由と依存関係

これらを単純に新語彙として追加するのではなく、研究調査からモデルを導出する。

## 今回編入する構想

DAM の目的を「HTML/CSS 実装前の表現構造モデル」から、より一般的な仮説へ拡張する。

> DAM は、デザインの目的・意味・構造・関係・表現・制約を、特定の媒体や実装形式から分離して記述し、人間・AI・解析器・生成器が共有できる中間表現を目指す。

この定義は現時点では provisional であり、研究によって修正可能とする。

### 生成

Creative Brief から DAM を構築し、DAM から編集可能な成果物を生成する。

### 局所編集

完成物全体を再生成するのではなく、自然言語による指示を DAM 上の変更へ変換する。変更対象外の内容・素材・設計判断をロックできることを重要要件とする。

### 評価と反復

Generator と Critic / Reviewer を分離し、生成・評価・比較・選択・再構成・精緻化を反復できるようにする。

### 媒体横断

当初の Reference Implementation は紙一枚物とするが、研究対象は Print に限定しない。Web/UI/Motion 等に共通する Core と媒体固有 Extension が存在するという仮説を検証する。

HTML/CSS は DAM そのものではなく、DAM の一つのレンダリング／実装先として扱う。

## 根拠の優先順位

DAM の仕様判断は次の優先順位で行う。

1. 再現可能な研究知見・一次資料・標準
2. 確立した専門実務・複数事例から得られる知見
3. DAM の実装・Corpus による検証結果
4. 個人の経験・直感・設計仮説

個人の経験は捨てず、研究対象となる observation / hypothesis として記録する。研究知見と矛盾する場合は、DAM 側を優先的に再検証する。

## 監査結果

現行 DAM は破棄せず発展させる価値がある。ただし、現行語彙を Core Specification として固定する段階ではない。

特に Struct / Prime / Affix / Field / Stack は、実務上有用な観察から生まれた候補概念として保持し、既存研究の概念体系との対応を監査した後に採否・再定義を決める。

既存の HTML/CSS 中心ロードマップは、DAM の一つの適用領域として残しつつ、上位に Research → Model → Generation → Evaluation の開発サイクルを置く必要がある。
