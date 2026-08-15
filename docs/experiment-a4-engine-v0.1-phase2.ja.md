# DAM v0.1 A4 Engine Experiment — Phase 2

Status: Experiment  
Date: 2026-08-15

## Scope

Phase 1 の reflow / prominence / SVG 実験に続き、局所編集を制約付きで扱えるか検証した。

追加対象:

- property-level preserve / lock
- hard constraint conflict resolution
- revision provenance
- multi-axis evaluation skeleton

## Implemented

### Property-level Preserve

`preserve-property` constraint を追加した。

Object 全体を固定せず、例として `hero.asset` を固定したまま `hero.geometry` を変更できる。

また、`headline.content` を hard preserve した場合、copy revision は `ConstraintViolation` として拒否する。

### Constraint Conflict Resolution

`increase_visual_prominence(..., factor=4.0)` のように canvas 外へ出る要求を与えた場合、hard `inside-canvas` constraint を優先し、scale を可能な最大値まで cap する。

Revision record には requested factor と applied factor、および constraint adjustment を記録する。

これにより、ユーザー要求を無言で破棄するのではなく「要求は4倍だったがhard constraintによりX倍へ調整した」という provenance を残せる。

### Revision Record

revision は結果だけでなく、次を返す。

- operation
- request
- applied
- constraint adjustments
- object/property diff
- post-revision validation
- preserve assertions（対象operationのみ）

これは将来的なAI reasoning logそのものではなく、機械的に検証可能な design revision provenance の最小形である。

### Multi-axis Evaluation Skeleton

`evaluate()` を追加した。

現時点の軸:

- constraint satisfaction
- reading order
- headline hierarchy

これは aesthetic score ではない。特に `headline_hierarchy` は現時点では簡単な diagnostic にすぎない。

単一の総合点へ圧縮せず、評価軸を個別に保持する設計を検証するための skeleton とする。

## Test Result

ローカル `unittest` は 6/6 passed。

1. copy change → reflow / unrelated content preserve
2. prominence change → hero asset preserve
3. excessive prominence request → hard canvas constraintによるcap
4. hard property lock → direct revision rejection
5. multi-axis evaluator output
6. SVG rendering

CLI smoke test:

- `validate` → `OK`
- `evaluate` → constraint / reading order / hierarchy の各軸をJSON出力

## Findings

### Preserve は constraint として扱える

`lock` をUI状態だけでなくDAMのconstraintとして持つ方向は成立する。ただし、将来は user lock / legal requirement / brand rule / production constraint 等のprovenanceを分ける必要がある。

### Hard constraint と design intent を同じ強さで扱わない

「もっと目立たせる」は preference / design intent であり、canvas boundary のような production constraint より優先度が低い。

したがって DAM は constraint の hard/soft だけでなく、priority / origin / rationale を必要とする可能性が高い。

### Requested State と Applied State を分ける必要がある

revision record で requested factor と applied factor が異なり得ることが確認できた。

これは自然言語指示 → design operation → constraint solving という将来のAIフローでも重要になる。

### Critic と Validator は分離すべき

constraint satisfaction は比較的決定的に検証できる。一方、hierarchy / typography / visual coherence 等は評価・推論を含む。

したがって将来は少なくとも Validator と Critic を概念的に分ける方がよい。

## Next

次の優先実験:

1. relation-aware layout operation
2. soft constraint / preference と複数hard constraintの競合
3. real typography metrics
4. semantic hierarchy / visual prominence のderived evaluation
5. Art Direction → operation candidates → Critic の閉ループ

この結果を DAM v0.1 schema の constraint / revision / evaluation セクションへ還元する。
