# Struct Core Candidate v0.1

Status: Superseded by `decision-struct-core.ja.md`  
Date: 2026-08-17

この文書はStructをDAM Coreへ昇格する前の検証記録である。

採用判断と現行仕様は `docs/decision-struct-core.ja.md` を正とする。

## Evidence retained

Core採用前に以下を確認した。

- Poster Overlay: Headline + Date
- Image + Caption
- Brand Lockup: Logo mark + Wordmark
- nested Struct: Card contains Brand Lockup
- Struct内部Relationと外部Relationの分離
- Struct変換とObject個別編集の競合ルール
- HTML/UIでのcross-medium applicability
- Motion/Timelineでのcross-medium applicability

媒体ごとに保存するRelationは異なるが、`複数Object/子Struct + 保存・再評価すべき内部Relation + 変換境界` という抽象が共通して成立した。

### Medium evidence

- Paper/SVG: relative-position / member-size / alignment
- HTML/UI: common-parent / member-order / member-style / content-role-binding
- Motion/Timeline: temporal-offset / duration / track / spatial/style treatment

### Nested Struct evidence

Parent Struct transformをdescendant leafへ伝播し、child Struct invariantも独立して再検証できることを確認した。Child-only transformはancestor invariantを壊す場合に拒否する。

### Withdrawn evidence

`Price + CTA` は一度Struct例として扱ったが、CTAはまずSemantic / Functional Roleであり、Struct自体ではないため根拠から撤回した。この反証はRoleとStructの区別を確立するEvidenceとして保持する。

## Outcome

当初設定したCore候補条件を満たしたため、2026-08-17にStructをCore採用した。

Core化では媒体別実装を単純統合せず、次へ分離した。

```text
Struct Core Contract
        ↓
Relation Adapter
  ├ HTML/UI
  ├ Paper/SVG
  └ Motion/Timeline
```

実用優先度はHTML/UIを第一とし、Paper/SVG・Motion/Timelineはsupported experimental adaptersとして維持する。
