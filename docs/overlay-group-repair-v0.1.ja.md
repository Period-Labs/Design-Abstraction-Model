# Overlay Group Repair v0.1

Status: Experimental  
Date: 2026-08-16

## Purpose

Poster OverlayでHeadlineだけを安全領域へ移動すると、Dateとの距離・alignment・reading orderが崩れ、局所的には安全でも構成として不自然になる可能性がある。

そこでv0.1では `headline + date` を一つの暗黙的overlay groupとして扱い、内部構成を保存したままgroup全体を平行移動する。

## Preserved invariants

- headline/dateのrelative x/y offset
- 各objectのwidth/height
- copy/content
- typography
- visual prominence / hierarchy attributes
- reading order (`headline -> date`)
- primary visual asset

## Repair loop

```text
Projected Poster Overlay
        ↓
Overlay group bounds
        ↓
Pixel + Semantic text-placement candidates
        ↓
Group translation trial
        ↓
Rebuild overlay analysis regions
        ↓
Pixel / Semantic Critic
        ↓
Placement risk comparison
        ↓
採用はriskが低下した場合のみ
```

Candidate utilityは同一risk時のtie-breakにのみ使い、デザイン品質点とは扱わない。

## Finding

単一Objectの安全性とCompositionの保存は別問題である。

したがって、将来のDAMではGroup / Structを単なる編集上の便宜ではなく、**複数Object間で保存すべき構成関係を持つ単位**として表現する必要がある可能性が高い。

ただしv0.1ではschemaへ即時固定せず、`headline + date` の暗黙groupで挙動を検証する。今後、CTA group、caption group、metadata groupなど複数ケースで再現した場合にCore候補へ昇格する。

## Limitation

- groupは平行移動のみ。内部reflowやscale変更はしない。
- 4x4 placement grid由来の粗い候補を使用する。
- group footprintがsafe cellより大きい場合でもhero内へclampするため、cell全体の安全性を保証しない。最終判断は再評価結果による。
- cover crop transformはまだ近似。
