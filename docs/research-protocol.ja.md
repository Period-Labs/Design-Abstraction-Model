# DAM Research Protocol

Status: Active  
Date: 2026-08-15

## Purpose

DAM の仕様判断を、検索で見つかった個別論文や設計者の直感へ過度に依存させないため、研究知見の収集・評価・採否の手順を定める。

## Research Unit

調査結果は「論文の要約」ではなく DAM の判断に利用可能な claim 単位で記録する。

各 claim は以下を持つ。

- claim
- concept
- source
- source type
- evidence level
- method / sample / dataset
- domain
- medium
- supports
- contradicts
- limitations
- DAM implication
- status

## Evidence Levels

### A — Strong

- peer-reviewed systematic review / meta-analysis
- 複数の独立研究で再現される知見
- 標準・仕様として確立し、DAM の対象に直接関係するもの

### B — Substantial

- peer-reviewed empirical study
- 十分に説明された dataset / benchmark による研究
- 専門家 interview / grounded theory 等の質的研究で方法が明示されているもの

### C — Exploratory

- peer-reviewed conceptual / position work
- preprint だが方法・評価が明確な最新研究
- 単一 prototype / small study

### D — Observation

- 実務経験
- DAM 内部実験
- design critique
- conversation-derived hypothesis

D は重要な研究起点だが、単独で Core specification の根拠にしない。

## Source Priority

優先:

- ACM / IEEE / Springer / major peer-reviewed venues
- Design Research Society 等の専門研究会
- 大学・研究機関の一次 publication
- 著者公開 paper / DOI landing page

補助:

- arXiv 等の preprint
- authoritative professional literature

原則として二次まとめ記事を仕様根拠にはしない。

## Search Domains

研究を次の stream に分ける。

1. Graphic Design theory / process
2. Visual perception / Gestalt
3. Information / visual hierarchy
4. Typography
5. Color / perception
6. Composition / layout / grid / space
7. Visual rhetoric / semiotics / art direction
8. Computational layout / controllable generation
9. Editable graphic representation / program synthesis
10. Human-AI co-creation / mixed initiative
11. Design critique / evaluation
12. Cross-medium / responsive / temporal representation

## Inclusion Criteria

- DAM の concept / relationship / generation / revision / evaluation に具体的 implication がある
- methodology または theoretical basis が確認できる
- source を追跡できる
- domain の違いを明示できる

## Exclusion / Caution

- 単なる生成品質ランキング
- prompt tips
- vendor marketing claim
- 「デザイン原則」と称する出典不明の一般論
- 特定 dataset の統計を普遍的 graphic design law とみなすこと
- UI/UX の知見を print graphic design へ無条件に一般化すること
- Gestalt の通俗的な簡略化を一次理論と同一視すること

## Contradiction Handling

研究知見が競合する場合は単純な多数決をしない。

- 対象 medium
- task
- participant expertise
- culture / language
- dataset
- evaluation method
- historical context

を比較し、条件付き rule または unresolved question とする。

## DAM Vocabulary Mapping

研究概念を既存 DAM 語彙へ強制的に変換しない。

各既存語彙は以下の状態を取る。

- retain
- revise
- split
- merge
- supersede
- provisional.unknown

新概念も、複数の既存概念を説明できる場合に Core candidate とする。

## Specification Promotion

Research claim から Core Specification へ昇格するには、原則として以下を満たす。

1. DAM の対象問題に必要である
2. 既存概念との境界が説明できる
3. 少なくとも B 相当以上の evidence、または複数 C + corpus validation がある
4. machine-readable representation の意味が定義できる
5. reference case で有用性または必要性を検証できる
6. medium-specific か Core かを明示できる

## Corpus Validation

理論だけでなく実例で反証する。

Reference case ごとに以下を記録する。

- artifact
- brief / intent
- elements
- inferred relations
- constraints
- design operations
- expected hierarchy
- DAM representation
- renderer output
- critique
- revision history
- model failure

## Research Output

研究 stream ごとに Research 文書を作り、最終的に以下へ集約する。

- Core Candidate Matrix
- Vocabulary Disposition
- Dependency Graph
- Evaluation Model
- Medium Extension Matrix
- Research Backlog

研究文書そのものを Specification と混同しない。
