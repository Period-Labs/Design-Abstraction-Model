# DAM Pattern Library Draft

このライブラリは DAM の中心資料です。

仕様を読ませるためではなく、実例から Struct / Stack / Field を見えるようにするための資料です。

## 1. Struct Patterns

Struct は Prime と Affix によって構成される二項の関係構造です。

### 1.1 Image - Caption

画像とキャプションの構造です。

Prime: image  
Affix: caption

使用例です。

- 商品写真 - 商品説明
- 店舗写真 - 店舗名
- 料理写真 - 料理名
- 施工写真 - 補足説明
- 人物写真 - 名前
- 図版 - 注釈

HTML例です。

```html
<figure class="struct image-caption">
  <img class="prime" src="" alt="">
  <figcaption class="affix">Caption</figcaption>
</figure>
```

CSS上の表現例です。

- キャプションを画像下に置く
- キャプションを小さくする
- キャプションを中央揃えにする
- キャプションを補足色にする

### 1.2 Title - Description

タイトルと説明文の構造です。

Prime: title  
Affix: description

使用例です。

- セクション見出し - リード文
- カードタイトル - 説明文
- サービス名 - サービス説明
- 商品名 - 商品説明
- 機能名 - 機能説明
- 店舗名 - 店舗説明

HTML例です。

```html
<div class="struct title-description">
  <h2 class="prime">Title</h2>
  <p class="affix">Description</p>
</div>
```

表現例です。

- Title を大きく、Description を小さくする
- 上下に配置する
- 左右に配置する
- Description の行長を制御する
- Title と Description の余白をサイト標準化する

### 1.3 Subtitle - Title

ショルダーコピーやサブタイトルとメインタイトルの構造です。

Prime / Affix は文脈により入れ替わります。

使用例です。

- 小さな英字 - 大きな日本語見出し
- 「ABOUT」 - 「私たちについて」
- 「FEATURE」 - 「選ばれる理由」
- キャッチコピー - メインコピー

HTML例です。

```html
<header class="struct subtitle-title">
  <p class="affix">ABOUT</p>
  <h2 class="prime">私たちについて</h2>
</header>
```

表現例です。

- subtitle を小さくする
- title を大きくする
- subtitle を上に置く
- subtitle をアクセントカラーにする
- title と subtitle を中央揃えにする

### 1.4 Japanese Title - English Title

日本語表記と英語表記の構造です。

Prime: primary language title  
Affix: secondary language title

使用例です。

- 会社概要 - COMPANY
- お知らせ - NEWS
- 商品一覧 - PRODUCTS
- 採用情報 - RECRUIT
- 店舗案内 - SHOP INFO

HTML例です。

```html
<h2 class="struct title-ja-en">
  <span class="prime">会社概要</span>
  <span class="affix">COMPANY</span>
</h2>
```

注意点です。

`span` の利用は HTML 上の制約による実装です。DAM上の本質は、言語違いの二項関係です。

### 1.5 Company - Information

会社名と情報群の構造です。

Prime: company  
Affix: information

使用例です。

- 会社名 - 住所
- 店舗名 - 営業時間
- ブランド名 - 説明
- 施設名 - アクセス情報
- 事業名 - 詳細情報

HTML例です。

```html
<div class="struct company-information">
  <h3 class="prime">Company Name</h3>
  <div class="affix">
    <p>Address</p>
    <p>Business hours</p>
  </div>
</div>
```

Affix が単一テキストではなく情報群になる代表例です。

### 1.6 Content - CTA

内容と行動導線の構造です。

Prime: content  
Affix: CTA

使用例です。

- 説明文 - 詳しく見る
- 商品紹介 - 購入する
- サービス説明 - 問い合わせる
- イベント案内 - 予約する
- 記事概要 - 続きを読む

HTML例です。

```html
<div class="struct content-cta">
  <div class="prime">
    <h2>Title</h2>
    <p>Description</p>
  </div>
  <p class="affix">
    <a href="">詳しく見る</a>
  </p>
</div>
```

表現例です。

- CTA を下に置く
- CTA を右側に置く
- CTA を目立たせる
- CTA と本文の距離をサイト標準化する

### 1.7 Icon - Label

アイコンとラベルの構造です。

Prime: icon  
Affix: label

使用例です。

- 電話アイコン - 電話番号
- 地図アイコン - 住所
- 時計アイコン - 営業時間
- SNSアイコン - サービス名
- チェックアイコン - 特徴文

HTML例です。

```html
<p class="struct icon-label">
  <span class="prime" aria-hidden="true"></span>
  <span class="affix">Label</span>
</p>
```

### 1.8 Avatar - Name

人物画像と名前の構造です。

Prime: avatar  
Affix: name

使用例です。

- スタッフ写真 - 氏名
- 代表写真 - 役職名
- ユーザーアイコン - ユーザー名
- 講師写真 - 肩書き

HTML例です。

```html
<div class="struct avatar-name">
  <img class="prime" src="" alt="">
  <p class="affix">Name</p>
</div>
```

### 1.9 Product - Price

商品と価格の構造です。

Prime: product  
Affix: price

使用例です。

- 商品名 - 価格
- 料理名 - 税込価格
- プラン名 - 月額料金
- コース名 - 金額
- サービス名 - 見積条件

HTML例です。

```html
<div class="struct product-price">
  <h3 class="prime">Product</h3>
  <p class="affix">¥1,650</p>
</div>
```

注意点です。

数値と単位は Struct として扱うか慎重に判断します。同一情報を成立させる構成要素に近い場合があります。

### 1.10 Question - Answer

質問と回答の構造です。

Prime: question  
Affix: answer

使用例です。

- FAQ
- 問い合わせ前の確認事項
- ヘルプ
- 注意事項

HTML例です。

```html
<div class="struct question-answer">
  <dt class="prime">Question</dt>
  <dd class="affix">Answer</dd>
</div>
```

実装上は `dl` と相性が良いパターンです。

## 2. Stack Patterns

Stack は Struct や要素の連続・反復関係です。

### 2.1 Card List

カードの連続です。

構成例です。

- 商品カード一覧
- 記事カード一覧
- スタッフカード一覧
- 事例カード一覧
- サービスカード一覧

HTML例です。

```html
<div class="stack card-list">
  <article class="struct title-description">
    <h3 class="prime">Title</h3>
    <p class="affix">Description</p>
  </article>
  <article class="struct title-description">
    <h3 class="prime">Title</h3>
    <p class="affix">Description</p>
  </article>
</div>
```

### 2.2 Text Stack

文章要素の連続です。

構成例です。

- リード文 + 本文
- 複数段落
- 注意文の連続
- 説明文の連続

同じ `p` でも、Stack を構成する場合と構成しない場合があります。

### 2.3 Feature Stack

特徴紹介の連続です。

構成例です。

- アイコン - ラベル
- タイトル - 説明
- 画像 - キャプション
- 番号 - 説明

### 2.4 Information Stack

情報項目の連続です。

構成例です。

- 会社情報
- 店舗情報
- 営業時間
- アクセス
- 料金表
- 連絡先

### 2.5 FAQ Stack

Question - Answer Struct の連続です。

HTML例です。

```html
<dl class="stack faq-list">
  <div class="struct question-answer">
    <dt class="prime">Question</dt>
    <dd class="affix">Answer</dd>
  </div>
</dl>
```

### 2.6 CTA Stack

複数の導線が連続する構造です。

構成例です。

- Primary CTA + Secondary CTA
- 電話 + Web予約
- 資料請求 + お問い合わせ
- 購入 + 詳細を見る

## 3. Field Patterns

Field は視覚表現を適用する領域です。

### 3.1 Hero Field

ページ冒頭の視覚領域です。

よく含まれるものです。

- subtitle - title
- title - description
- content - CTA
- image - caption
- ornament

### 3.2 Feature Field

特徴紹介の視覚領域です。

よく含まれるものです。

- section header struct
- feature stack
- icon-label struct
- title-description struct

### 3.3 Product Field

商品一覧や商品紹介の視覚領域です。

よく含まれるものです。

- product stack
- image-caption struct
- product-price struct
- content-CTA struct

### 3.4 Company Field

会社情報・店舗情報の視覚領域です。

よく含まれるものです。

- company-information struct
- information stack
- map ornament or media
- content-CTA struct

### 3.5 CTA Field

行動導線の視覚領域です。

よく含まれるものです。

- title-description struct
- content-CTA struct
- CTA stack
- ornament

### 3.6 Footer Field

ページ下部の視覚領域です。

よく含まれるものです。

- logo-company struct
- navigation stack
- information stack
- copyright text

## 4. Anti Patterns

### 4.1 見た目 class の直書き

避けたい例です。

```html
<div class="big-red-title rounded-shadow-card">
```

理由です。

意味・構造・表現が混ざり、サイト標準の変更に弱くなります。

### 4.2 CSS Library の露出

避けたい例です。

```html
<div class="text-xl font-bold mt-8 rounded-lg shadow-md">
```

DAM の方針では、CSS Library は Site Base CSS または Site Decoration CSS が隠蔽します。

### 4.3 title-description の乱立

初期には便利ですが、増えすぎると抽象化されません。

```html
<div class="title-description">
<div class="image-caption">
<div class="subtitle-title">
```

これらは個別名としてではなく、Struct のパターンとして整理します。

### 4.4 wrapper の過剰化

避けたい例です。

```html
<div class="content">
  <div class="content-inner">
    <div class="content-body">
```

Content は DAM 必須概念ではなく、必要な場合の wrapper として扱います。

## 5. Pattern Record Template

新しいパターンは次の形式で記録します。

```md
# Pattern Name

## Type

Struct / Stack / Field / Ornament

## Structure

Prime:
Affix:

## Examples

-

## HTML Mapping

## Site Base CSS Mapping

## Variations

## Notes
```
