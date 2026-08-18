# DAM Candidate Search Loop Experiment

Status: Experiment  
Date: 2026-08-15

## Purpose

Art Direction や自然言語指示から得た候補操作を即時確定せず、複数候補を DAM state に適用し、hard constraint / relation / objective-specific critique を通したうえで比較選択できるかを検証する。

## Loop

```text
Instruction / Art Direction
        ↓
Candidate Operations
        ↓
Apply independently to baseline DAM
        ↓
Hard Constraint Gate
        ↓
Relation Evaluation
        ↓
Objective-specific Critic
        ↓
Candidate Comparison
        ↓
Selected DAM State
```

各 candidate は同一 baseline から独立して生成する。candidate A の変更結果を candidate B の入力に暗黙継承しない。

## Implemented Operations

- `increase-primary-visual`
- `reduce-secondary-prominence`
- `increase-whitespace`（soft `vertical-gap` relation が存在する場合のみ）

これらは universal design rule ではなく、探索可能な operation hypothesis である。

## Comparison Policy

`comparison_score` は aesthetic score ではない。

現在は以下を組み合わせた、同一 objective 内でのみ使う探索utilityである。

- hard validity
- relation satisfaction
- objective-specific diagnostic

`primary-visual-focus` の場合は、primary visual の scalar prominence だけでなく、最も強い他要素との差を比較する。

## Important Separation

### Critic vs Search Utility

Critic は hierarchy / typography / constraint / intent fit 等の複数軸を返す。

Search Utility はその時点の目的に応じて、Critic / Validator の一部を候補比較用に重みづけする。

したがって DAM は universal `design_score` を持たない。

### Candidate vs Decision

Art Direction Planner の候補は決定ではない。

```text
art direction
  → candidate operation
  → contextual application
  → validation
  → critique
  → selection/rejection
```

という経路を取る。

## Findings

1. 生成エージェントが一つの答えを直接出す必要はない。
2. DAM を中心に candidate state を複数持つ方が、局所的な比較と再現が容易である。
3. Hard constraint は候補選択以前の gate として扱える。
4. Relation satisfaction と aesthetic/intent evaluation は分離した方がよい。
5. Art Direction の解釈は candidate generation として実装すると、研究知見の不確実性を保持できる。

## Next

- 複数 operation を組み合わせる beam / bounded search
- soft constraint の重みと競合解決
- intent / brief fidelity を objective-specific critic に接続
- typography metrics を実 measurement provider に接続
- selected candidate の provenance と rejected candidate 理由を永続化
