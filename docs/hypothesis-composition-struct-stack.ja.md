# Hypothesis: Composition — Struct | Stack

Status: Hypothesis  
Date: 2026-08-18

## 提案

DAMにおけるCompositionは、その主要な構造単位を `Struct` と `Stack` で記述できるのではないか、という仮説を置く。

```text
Composition
├─ Struct
└─ Stack
```

これは「あらゆるレイアウトがStructとStackである」という主張ではない。

`Struct` と `Stack` は意味・構成上の構造を記述し、縦並び・横並び・Grid・Overlayなどの視覚的配置はLayout / Projection側の責務とする。

## Struct

Structは、異なる2項の間にある意味的・構成的関係を表す。

例:

- Image — Caption
- Title — Description
- Logo mark — Wordmark
- Bullet — Description
- Number — Description
- Term — Description

Structは単なる2要素の隣接ではない。2項の関係自体が保存・再利用・変換の対象になる。

## Stack

Stackは、同一または同型の構造単位の反復を表す。

異質な要素が単に縦・横へ並んでいることをStackとは呼ばない。それはComposition / Layoutの問題である。

箇条書きは典型例となる。

```text
Stack
├─ Struct(Bullet, Description)
├─ Struct(Bullet, Description)
├─ Struct(Bullet, Description)
└─ Struct(Bullet, Description)
```

番号付きリストやdefinition listも同様に記述できる。

```text
Stack
├─ Struct(Number, Description)
├─ Struct(Number, Description)
└─ Struct(Number, Description)
```

```text
Stack
├─ Struct(Term, Description)
├─ Struct(Term, Description)
└─ Struct(Term, Description)
```

## CompositionとLayoutの分離

同じStackでも視覚的表現は異なり得る。

例えば商品カードの反復がStackである場合、そのStackは媒体・viewport・Art Directionに応じて、縦リスト、横並び、Grid、CarouselなどへProjectionできる。

```text
Stack<ProductCard>
        ↓ Layout Projection
vertical / horizontal / grid / carousel / ...
```

したがって、`Stack = Grid` ではない。

- Struct / Stack: 意味・構成上の構造
- Composition: Struct / Stack等を組み合わせた全体構成
- Layout / Projection: 構造を視覚空間へ表出する方法

という責務分離を仮説とする。

## 未確定事項

現時点では、Compositionが本当に `Struct | Stack` だけで閉じられるかは未確定である。

特に以下を反例候補として検証する。

- Composition直下に単独Objectが必要となるケース
- 単独の画像・見出しなど、明示的な二項関係や反復を持たないように見える構成
- 複数中心・複数anchorを持つ構成
- Diagram / Networkなど多項関係が強い構成
- Responsive変換によって構造分解そのものが変化するケース

JSONとして表現可能かではなく、意味を失わず、自然な編集操作・変換・Projectionを導けるかを検証基準とする。

## Reference Case: Bullet List

箇条書きは本仮説の初期Reference Caseとする。

DAM上では `Bullet — Description` をStruct、その同型反復をStackとして扱える可能性が高い。

HTMLへのProjection例:

```text
DAM                         HTML
Stack                       ul / ol / dl
 └ Struct                   item
    ├ marker / term         ::marker / dt / equivalent
    └ description           content / dd / equivalent
```

HTMLの具体要素へ一対一に固定するものではなく、意味構造から媒体表現へのProjection例として扱う。

## 次の検証

既存・実在デザインを対象に `Composition → Struct | Stack` へ分解し、成立例を集めるのではなく反例探索を優先する。

Coreへ採用する条件は、複雑な構成を無理に二項化・反復化せず、編集可能性と意味構造を保持したまま説明できることである。
