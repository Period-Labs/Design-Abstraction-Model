# DAM AI Mapping / Algorithm Draft

## 目的

AI がデザインカンプ、スクリーンショット、HTML から DAM 構造を推論し、HTML classing と CSS API へ接続できるようにします。

## 入力

- 画像
- スクリーンショット
- HTML
- Figma-like layer tree
- Markdown
- 既存CSS

## 出力

- Section 候補
- Field 候補
- Struct 候補
- Prime / Affix 候補
- Stack 候補
- Ornament 候補
- HTML mapping
- CSS API mapping
- Lint warnings
- Refactor suggestions

## 推論手順

### Step 1: 視覚領域を分割する

Section と Field を推論します。

判断材料です。

- 大きな背景差
- 余白
- コンテンツ幅
- 見出しの切り替わり
- 視覚的なまとまり
- CTA の目的
- 装飾範囲

### Step 2: Struct 候補を検出する

二項の関係構造を探します。

判断材料です。

- 近接している
- サイズ差がある
- 主副関係が見える
- 一方がもう一方を受けている
- セットで一つの意味を作る
- 片方がCTAとして働く
- 言語違い・表記違いの組み合わせ

### Step 3: Prime / Affix を推論する

基準表現を Prime、接続表現を Affix とします。

判断材料です。

- 視覚的な強さ
- 読む順序
- HTML上の意味
- 情報の中心性
- サイト内パターン
- 同一Field内の反復

### Step 4: Stack を推論する

連続・反復している構造を Stack とします。

判断材料です。

- 同型の要素が連続している
- 同じ視覚ルールで並んでいる
- リストとして認知される
- card / item / row として反復している
- `p` や `article` などが複数並ぶ

### Step 5: Ornament を推論する

意味を持つ本文情報ではない視覚要素を Ornament とします。

判断材料です。

- 背景的な画像
- 装飾SVG
- あしらい
- 罫線
- パターン背景
- アニメーション専用要素
- 読み上げ不要な要素

### Step 6: HTMLへマッピングする

DAM は HTML 要素名を固定しません。文書意味に適した HTML を選びます。

例です。

- image-caption → `figure` / `figcaption`
- title-description → `header` + `h2` + `p` または `div`
- question-answer → `dl` / `dt` / `dd`
- content-CTA → `div` + `a` または `button`
- ornament → `aside` または `div aria-hidden="true"`

### Step 7: CSS APIへ接続する

Site Base CSS に接続します。

AI は Tailwind 等の utility を直接HTMLへ大量に付けない方針を優先します。

## 内部表現案

```yaml
document:
  dam_version: "0.1"
  sections:
    - id: hero
      fields:
        - id: hero-main
          structs:
            - id: hero-heading
              pattern: subtitle-title
              prime:
                selector: h1
                content_type: text
              affix:
                selector: .eyebrow
                content_type: text
            - id: hero-cta
              pattern: content-cta
              prime:
                selector: .hero-copy
              affix:
                selector: .button
          stacks: []
          ornaments:
            - selector: .hero-ornament
              aria_hidden: true
```

## Confidence

AI は推論結果に confidence を付けます。

```yaml
confidence:
  struct: 0.91
  prime_affix: 0.78
  html_mapping: 0.82
```

## Linter Rule 例

```yaml
rules:
  - id: figure-text-affix
    detect: figure > text-node
    suggest: wrap with figcaption.affix

  - id: ornament-without-hidden
    detect: ornament without aria-hidden
    suggest: add aria-hidden when non-semantic

  - id: utility-leak
    detect: excessive utility classes in HTML
    suggest: move to Site Base CSS

  - id: missing-struct-role
    detect: struct without prime or affix
    suggest: assign prime/affix or remove struct
```

## Refactor 方針

Refactor は推論に基づいて行います。

安全度を分けます。

### Safe

- class の追加
- `aria-hidden` の追加
- wrapper なしの text node を適切な要素で包む
- utility class を Site Base CSS へ移す準備

### Review Required

- `div` を `section` に変換
- heading level の変更
- `a` と `button` の入れ替え
- DOM構造の大きな変更

### Unsafe

- 意味が不明な要素の削除
- alt の自動生成
- CTA文言の変更
- heading階層の強制変更
