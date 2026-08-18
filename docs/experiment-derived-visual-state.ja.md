# Experiment: Derived Visual State and Relative Prominence

Status: Experimental  
Date: 2026-08-15

## Observation

A4 Reference Caseで `primary visualを強める` revisionを実際にSVGへrenderして比較した。

Revisionはprimary visualの面積を増やし、asset/content preserveを満たした。しかし、人間が見る「主役になった」という変化は面積増加ほど明確ではなかった。

この結果は `visual_prominence` を単一Objectのauthored propertyとして扱うだけでは不十分であることを示す。

## Finding

Visual prominenceは少なくとも以下との相対関係からrender後に評価されるDerived Stateとして扱う必要がある。

- relative area / scale
- typographic weight of competing elements
- contrast
- whitespace around the object
- grouping / separation
- position and reading sequence
- surrounding visual density
- crop / image content（将来）

したがって次を分離する。

### Authored / Requested State

例: `hero prominenceをincreaseしたい`

### Design Operations

例:

- hero scaleを増やす
- headlineのvisual weightを下げる
- secondary informationを弱める
- hero周辺のwhitespaceを増やす
- groupingを再構成する

### Derived / Evaluated State

render後にrelative prominence、hierarchy、grouping、whitespace、constraint satisfaction等を評価する。

## Consequence

`visual_prominence: 0.9` のような値をrendererへの直接命令として扱わない。

Prominenceはintent / targetとして保持できるが、その実現方法は複数operation candidateを生成してrender/evaluateする。

## Candidate Search

次の実験では単一operationではなく複数operationの組合せを探索する。

例:

```text
A: hero scale increase
B: secondary typography de-emphasis
C: whitespace increase
D: grouping adjustment

A
A+B
A+C
B+C
A+B+C
...
```

組合せ爆発を避けるためbounded searchを使用する。各candidateは同一baseline DAMから生成し、hard constraint / preserveを適用後にrender-derived metricsとCriticで比較する。

## Architectural Feedback

暫定pipelineを次へ更新する。

```text
Intent / Revision Request
        ↓
Candidate Design Operations
        ↓
Constraint / Preserve
        ↓
Relation / Typography / Composition Solver
        ↓
Renderer
        ↓
Derived Visual State
        ↓
Validator + Multi-axis Critic
        ↓
Candidate Selection
        ↓
Versioned DAM State
```

この実験は「design intent」と「visual parameter」を直接一対一対応させない根拠として保持する。
