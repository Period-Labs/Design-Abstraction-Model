# DAM Specification Draft

## 目的

Design Abstraction Model（DAM）は、デザインに頻出する表現構造と関係を、HTML/CSS 実装の前段で扱うためのモデルです。

出発点は、二項構造に対してサイト固有の視覚表現を一箇所で規定したい、という問題です。

たとえば次のような構造です。

- image - caption
- title - description
- subtitle - title
- title-ja - title-en
- company - information
- content - CTA

これらを個別の `image-caption` や `title-description` として扱うのではなく、共通する構造として扱います。

## 基本語彙

### Section

Section は、文書上・意味上の大きな区切りです。

HTML の `<section>` と対応する場合がありますが、DAM の Section は HTML 要素名そのものではありません。

Section は、背景色・背景画像・大きな余白など、領域全体にかかる視覚表現を持つことがあります。

### Field

Field は、Section 内に設ける視覚表現の領域です。

Field は、視覚デザインを適用する範囲を限定します。背景、余白、装飾、視線誘導、コンテンツ幅などを扱うための領域です。

Field は Struct ではありません。Field の中に Struct や Stack や Ornament が配置されます。

### Struct

Struct は、Prime と Affix によって構成される二項の関係構造です。

Struct は「2つ並んでいるもの」ではありません。主たる表現と、それに付加・接続される別表現が、一つの表現構造を作る場合に Struct として扱います。

代表例です。

- image - caption
- title - description
- subtitle - title
- title-ja - title-en
- company - information
- content - CTA

Struct は HTML 要素ではありません。`figure` が Struct になることもありますが、`figure` と Struct は同義ではありません。

### Prime

Prime は、Struct 内で基準となる表現です。

Prime は「最も重要なもの」ではありません。その Struct において、どちらを基準表現として扱うかを示します。

### Affix

Affix は、Prime に接続される別表現です。

Affix は単なる説明文ではありません。キャプション、補足、別言語表記、CTA、情報群など、Prime と関係を持つ表現を含みます。

### Stack

Stack は、Struct または要素が連続・反復して扱われる関係です。

Stack はラッパー要素ではありません。同じ `p` 要素でも、Stack を構成する場合と構成しない場合があります。

### Ornament

Ornament は、意味を持つ本文情報ではなく、視覚表現のために置かれる要素です。

装飾画像、背景的SVG、あしらい、罫線、視覚演出などが該当します。

HTML では `aside` や `aria-hidden="true"` を用いる場合があります。

## 基本構造

典型的な構造は次のようになります。

```html
<section class="section">
  <div class="field">
    <header class="struct">
      <h1 class="prime">Title</h1>
      <p class="affix">Description</p>
    </header>

    <div class="stack">
      <article class="struct">
        <h2 class="prime">Item title</h2>
        <p class="affix">Item description</p>
      </article>
    </div>

    <aside class="ornament" aria-hidden="true"></aside>
  </div>
</section>
```

これは実装例であり、DAM の概念そのものではありません。

## HTMLとの関係

HTML は文書上の意味を担当します。

DAM は、HTML 上またはデザイン上に存在する表現関係を扱います。

たとえば次は HTML と DAM の対応が比較的素直な例です。

```html
<figure class="struct">
  <img class="prime" src="" alt="">
  <figcaption class="affix">Caption</figcaption>
</figure>
```

ただし、`figcaption` は Affix そのものではありません。`figcaption` は HTML 実装であり、Affix は DAM 上の役割です。

## CSSとの関係

DAM class は、見た目を直接表す名前ではなく、CSS へ構造を渡す API として扱います。

Site Base CSS は、「このサイトではこの構造をどう表現するか」を規定します。

CSS Library は Site Base CSS または Site Decoration CSS の下に隠蔽します。HTML や上層CSSが Tailwind 等の実装詳細に直接依存しないようにします。

CSS レイヤーの考え方です。

1. DAM class
2. Base CSS
3. Site Base CSS
4. Site Decoration CSS
5. CSS Library

## Site Base CSS

Site Base CSS は、サイト内で使う意味上・構造上のクラスを基本スタイルへ接続します。

例です。

```scss
.article-summary {
  @include dam-struct(
    $prime: ".article-summary__title",
    $affix: ".article-summary__description"
  );
}
```

実際に mixin を使うかどうかは実装に依存します。重要なのは、構造に対してサイト標準の視覚表現を与えることです。

## Site Decoration CSS

Site Decoration CSS は、固有の表現意味を具体的な視覚属性へ変換します。

例です。

- button.leading
  - color
  - shape
  - shadow
  - motion
  - spacing
  - typography

`leading` は単なる色名ではなく、「主要導線として扱う」という表現意味です。

## Metadata

HTML 文書は DAM 準拠を宣言できます。

```html
<meta name="dam-version" content="0.1">
<meta name="dam-profile" content="period-default">
```

これはブラウザ標準ではなく、AI・Analyzer・Linter・Compiler が参照するためのメタ情報です。

## 保留事項

- Struct を「二項構造」として固定するか、「関係構造」として拡張可能にするか
- Stack の内部表現
- Section と Field の境界
- DAM class を HTML に直接書くか、SCSS/YAML 側で関係宣言するか
- AI が推論しやすい中間表現
