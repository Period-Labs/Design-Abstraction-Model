# DAM Research: Hierarchy, Grouping, Typography, Critique

Status: Research / Provisional  
Date: 2026-08-15

## Purpose

DAM Core 候補のうち、Hierarchy、Grouping、Typography、Evaluation、Medium Projection を追加調査し、既存 DAM 語彙との関係を整理する。

本書は仕様ではない。各主張は研究結果に基づく provisional mapping として扱う。

## 1. Hierarchy は単一属性ではない

デザインにおける hierarchy を `importance` の一値に縮約するのは危険である。

Google Research の URL2Video では、Web ページから動画へ媒体変換する際、HTML hierarchy、視覚的 salientness、rendered size、ordering など複数の情報を組み合わせて asset group の priority を推定している。これは semantic ordering と visual prominence が関連しつつ同一ではないことを示唆する。

Source:
- Automatic Video Creation From a Web Page / URL2Video, UIST 2020
- https://research.google/people/104956/

Google PAIR の Hierarchy & Emphasis guidance でも、情報構造と視覚的 emphasis の対応が理解・scan・context switching に影響することが整理されている。

Source:
- https://sites.research.google/datacardsplaybook/patterns/hierarchy-and-emphasis/

### DAM implication

少なくとも以下を分離して保持できるモデルを検討する。

- semantic importance
- reading / consumption order
- visual prominence
- interaction priority（interactive medium）
- temporal priority（temporal medium）

`Prime` を「最も重要な要素」と定義しないという現行 DAM の判断は妥当である。一方、Prime / Affix だけでは hierarchy 全体を表現できない。

## 2. Grouping は semantic と perceptual の両方を持つ

Google Research の semantic grouping guidelines は、意味的に関連する UI 要素が適切に grouped されることを coherent semantic structure にとって重要とし、人間のデザイナーによる grouping 判断を実装可能な guidelines / computational metrics に変換している。

Source:
- Towards Semantically-Aware UI Design Tools: Design, Implementation, and Evaluation of Semantic Grouping Guidelines, 2023
- https://research.google/pubs/towards-semantically-aware-ui-design-tools-design-implementation-and-evaluation-of-semantic-grouping-guidelines/

LAMPRET では document を text / table / image 等の multimodal blocks に分け、block-level connection と block order を階層的に学習している。

Source:
- LAMPRET: Layout-Aware Multimodal PreTraining for Document Understanding, 2021
- https://research.google/pubs/lampret-layout-aware-multimodal-pretraining-for-document-understanding/

### DAM implication

Grouping は単なる wrapper や近接配置ではない。

候補として以下を分離する。

- semantic group: 意味上のまとまり
- perceptual group: 視覚的に一まとまりとして知覚される集合
- structural group: document / component hierarchy 上の集合
- repeated group: 同型反復による集合

現行 `Field` は perceptual region の候補、`Stack` は repeated group の候補として残せるが、どちらも Grouping の同義語にはしない。

## 3. Typography は独立装飾ではなく情報・知覚機能を持つ

Typography は単なる font family 選択ではない。

Google Research の typographic style 研究は typeface の style 自体を学習可能な一貫した visual characteristic として扱っている。また Immediate Gestalt では size、repetition、font 等の presentation characteristics によって多数の語が一つの shape / texture として知覚されることを示している。

Sources:
- Learning typographic style: from discrimination to synthesis, 2017
  https://research.google/pubs/pub46528
- Immediate Gestalt: Shapes, Typography and (Quite Irregular) Packing, 2020
  https://research.google/pubs/immediate-gestalt-shapes-typography-and-quite-irregular-packing/

### DAM implication

Typography は renderer 固有 styling として完全に下層へ追いやるべきではない。

少なくとも次を分離して考える。

- text semantic role
- typographic role / hierarchy
- typeface style
- size / weight / spacing / line metrics
- composition relationship
- legibility / readability constraints

Typography を Core に置くか Static/Web 共通 extension に置くかは未確定。ただし semantic hierarchy と visual hierarchy の bridge として DAM 上に明示的 representation が必要な可能性が高い。

## 4. Critique / Evaluation は多軸であるべき

TASTE はプロのデザイナーによる AI generated graphic design の評価を、typography、visual hierarchy、color harmony、layout、brief fidelity 等の複数 criterion に分けて収集している。単一の holistic preference では専門家の評価構造を潰してしまうことが問題設定になっている。

Source:
- TASTE: A Designer-Annotated Multi-Dimensional Preference Dataset for AI-Generated Graphic Design, 2026
- https://arxiv.org/abs/2605.20731

さらに TASTE の報告では、既存 VLM judge / T2I scorer は designer majority と十分高い一致を示しておらず、Critic を単純に既成 vision model の美的スコアへ委ねることにも注意が必要である。

### DAM implication

Evaluation は少なくとも multi-dimensional vector として扱う。

初期候補:

- brief fidelity / intent fit
- semantic clarity
- hierarchy
- typography
- layout / spatial coherence
- color harmony
- visual coherence
- legibility / readability
- constraint satisfaction
- medium fit

これらを固定リストとせず、媒体・目的・研究根拠に応じて extension 可能にする。

`Linter` は Evaluation の一部であり、Evaluation 全体ではない。

## 5. Local Revision は parameter / constraint operation として扱える

StructuredEdit は graphic design editing を pixel regeneration ではなく typography、layout、visual hierarchy 等の parameter manipulation として扱い、hard design constraints を明示的に組み込んでいる。

Source:
- StructuredEdit: Constraint-Aware Graphic Design Editing via Differentiable Parameter Propagation, 2026
- https://arxiv.org/abs/2607.04612

DesignAsCode は editable graphic generation を Semantic Plan → Implement → Visual-Aware Reflection の closed loop で扱い、open-loop generation の visual dissonance を問題としている。

Source:
- DesignAsCode: Bridging Structural Editability and Visual Fidelity in Graphic Design Generation, 2026
- https://arxiv.org/abs/2602.17690

### DAM implication

`revise` は artifact 全体の再生成 command ではなく、次の構造を持つ design operation としてモデル化する価値が高い。

- target
- requested intent
- editable parameters
- hard constraints
- soft constraints
- preserve / lock
- dependent parameters
- evaluation criteria
- resulting diff

Dependency propagation は DAM Core の強い候補になる。

## 6. 媒体横断モデルの根拠

URL2Video は Web page の content / hierarchy / font / color / graphical layout を抽出し、aspect ratio と duration という別媒体の constraints の下で video scene へ再構成している。

これは Web と Video が同じ output representation を共有することを意味しない。しかし、少なくとも content hierarchy、asset role、style、spatial organization の一部を媒体間で transfer できることを示す具体例である。

### DAM implication

`Core + Medium Projection / Extension` 仮説は維持する。

ただし Core を「全媒体に同じ property が存在する集合」と定義しない。より適切には、媒体固有表現へ投影可能な上位の semantic / relational / constraint representation として定義する可能性がある。

## 7. Visual Rhetoric / Art Direction

2026 年の Visual Metaphor Transfer 研究は、reference image の pixel appearance ではなく underlying abstract logic / relational invariant を schema として抽出し、別 subject へ再 materialize する multi-agent pipeline を提案している。

Source:
- Beyond Pixels: Visual Metaphor Transfer via Schema-Driven Agentic Reasoning, 2026
- https://arxiv.org/abs/2602.01335

### DAM implication

Art Direction を単なる `style: luxury` のような flat token としない。

候補:

```text
Art Direction / Rhetorical Intent
           ↓
  abstract visual strategy
           ↓
 relations / hierarchy / typography / color / imagery / space
           ↓
 concrete parameters
```

これにより「高級感」「親しみ」「緊張感」「権威性」等は、直接 renderer parameter ではなく複数 design decisions を誘導する上位 concept として扱える。

この mapping は今後の研究課題であり、現時点では ontology を固定しない。

## Revised Core Hypothesis

現段階では次の構造が有力である。

```text
Intent / Context
      ↓
Content + Semantic Roles
      ↓
Semantic Relations / Grouping / Hierarchy
      ↕
Constraints / Dependencies / Preserve
      ↓
Design Operations
      ↓
Visual Hierarchy / Composition / Typography / Expression
      ↓
Medium Projection
      ↓
Artifact
      ↓
Multi-axis Evaluation
      └────────────→ Revision
```

これは tree ではなく graph と operation log の組合せになる可能性が高い。

## Existing DAM Vocabulary Mapping

| Existing term | Current interpretation | Status |
| --- | --- | --- |
| Section | semantic / structural region candidate | revise |
| Field | perceptual / visual region candidate | revise |
| Struct | named relationship pattern candidate | retain as subtype candidate |
| Prime | reference role inside a relation | provisional |
| Affix | attached role inside a relation | provisional |
| Stack | repeated-group / repeated-operation candidate | revise |
| Ornament | non-primary informational visual role; rhetoric issue remains | revise |

## Consequences for v0.1

DAM v0.1 schema を急いで固定しない。

先に以下を定義する。

1. Element / Object identity
2. Semantic Role
3. Relation
4. Group
5. Hierarchy dimensions
6. Constraint / Preserve
7. Design Operation
8. Evaluation result
9. Provenance / confidence
10. Medium projection boundary

Typography / Color / Art Direction は、その後この skeleton にどのように接続されるかを検証する。
