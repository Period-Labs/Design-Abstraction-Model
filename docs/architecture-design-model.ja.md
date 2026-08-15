# Design Abstraction Model Architecture

Status: Provisional  
Date: 2026-08-15

## Scope

Design Abstraction Model（DAM）は、特定のレンダリング形式に依存せず、デザインを機械的に推論・編集・評価・生成するための中間表現を目指す。

本書の構造は確定 ontology ではない。研究と Reference Implementation によって検証するための architecture hypothesis である。

## Design Pipeline

```text
Creative Brief / Existing Artifact
              ↓
      Design Interpretation
              ↓
             DAM
              ↕
 Specialist Reasoning / Critics
              ↓
        Medium Projection
              ↓
   Renderer / Implementation
              ↓
       Editable Artifact
              ↓
     Evaluation / Revision
              └────────→ DAM
```

重要な原則は、生成物を唯一の状態として扱わないことである。DAM を継続的な design state とし、成果物はその projection とする。

## Model Layers — Working Hypothesis

研究開始時の探索軸として以下を置く。

### Context

Audience、利用環境、媒体、サイズ、制作・配信条件など。

### Intent

何を伝え、理解・感情・行動にどのような変化を起こしたいか。

### Content / Message

コピー、情報、画像素材、ロゴ、必須表示事項など、伝達対象となる内容。

### Semantic Structure

headline、caption、CTA、evidence、product、note 等、内容が担う意味的役割。

### Information Structure

hierarchy、grouping、reading order、importance、association 等。

### Art Direction

taste、tone、mood、cultural reference、brand expression 等。これらを単一の style prompt とせず、下位の design decision へ影響する概念として扱う。

### Relationships

要素間の association、grouping、alignment、proximity、contrast 等。既存 DAM の Struct / Prime / Affix / Stack はこの領域の候補モデルとして再検証する。

### Composition / Expression

layout、grid、space、typography、color、visual treatment、image crop、decoration 等。

### Constraints

固定素材、変更禁止属性、production requirement、accessibility、responsive behavior 等。

### Evaluation

legibility、hierarchy、harmony、intent fit、medium fit 等。評価軸そのものも研究知見から定義する。

## Dependency Model

DAM は単なるプロパティ集合ではなく依存関係を持つ。

例として `high-end` という Art Direction は、直接的な色や座標ではない。Typography、information density、whitespace、image treatment、decoration 等の複数判断へ影響しうる。

したがって、概念は可能な限り次の情報を持てる構造を検討する。

```text
Concept
├─ definition
├─ inputs
├─ outputs
├─ affects
├─ affected_by
├─ constraints
├─ evaluation
├─ evidence
└─ confidence
```

この形式自体も研究対象である。

## Human Interface vs Internal Model

研究知見をそのまま人間向け操作項目にしない。

人間は「もう少し上品に」「商品を主役に」「写真は変更しない」のようなアートディレクションを行えるべきである。

AI はそれを内部の hierarchy、typography、density、spacing、visual weight 等の変更候補へ解釈し、DAM に対する差分として提案・適用する。

専門概念を理解することを利用条件にしない。

## Change Model

局所編集を第一級の機能とする。

変更には少なくとも次を区別する必要がある。

- target
- intent of change
- preserved / locked properties
- affected dependencies
- proposed changes
- evaluation result

例:

```yaml
change:
  target: headline
  intent: increase-prominence
  preserve:
    - copy
    - primary-visual
    - art-direction
```

YAML schema は未確定であり、例示のみとする。

## Medium Independence

Core + Extensions が成立するかを検証する。

### Static / Print Reference

最初の Reference Implementation。A4 等の紙一枚物を対象とし、SVG を初期レンダリング形式候補とする。

### Web / Interactive Extension

responsive behavior、interaction、state、navigation、accessibility 等を追加する可能性がある。HTML/CSS は projection / implementation target とする。

### Temporal Extension

time、duration、entrance/exit、movement、synchronization、temporal hierarchy 等を追加する可能性がある。動画・motion graphics を対象とする。

これらの分類は確定しない。既存研究により別の分割が妥当であれば変更する。

## Agent Architecture

Multi-agent は目的ではなく、DAM の各領域を専門的に推論・評価する実装手段の候補とする。

初期仮説:

```text
Director
├─ Content / Copy
├─ Visual
└─ Composition
   ├─ Typography
   └─ Layout

Critic(s)
   ↓
Director / DAM revision
```

Agent 境界は ontology より先に固定しない。研究および実験から、独立して調整可能な設計単位を特定した後に決める。

## Rendering

DAM と成果物形式を分離する。

初期候補:

```text
DAM
├─ SVG → PDF / raster preview
├─ HTML/CSS
└─ future renderers
```

最初の目標は完成画像の一発生成ではなく、意味と構造を保持した editable artifact の生成である。

## Open Questions

- デザインの媒体横断 Core は実在するか
- Struct は primitive として妥当か
- semantic hierarchy と visual hierarchy をどう分離・接続するか
- Art Direction をどの粒度でモデル化するか
- aesthetic evaluation をどこまで形式化できるか
- dependency propagation と lock をどう表現するか
- design reasoning の provenance をどこまで保持するか
- DAM と既存 design system / scene graph / document model / layout representation の境界は何か
