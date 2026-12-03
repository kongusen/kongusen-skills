# Evidence and validation

Use this reference to connect model elements to real material and to control epistemic status.

## Evidence sources

Useful sources include forms, contracts, regulations, standards, operating manuals, API documentation, database structures, logs, real cases, and domain expert statements. Record the source identity, date or version when available, and the exact claim it supports.

## Evidence record

```yaml
id: EVD-001
source_type: document
source: ""
locator: ""
observed_claim: ""
supports_ids: []
contradicts_ids: []
collected_at: ""
verification_status: supported
notes: ""
```

`supports_ids` and `contradicts_ids` should point to object, relation, action, transition, rule, counterexample, or gap IDs. One source may produce multiple evidence records when its claims differ.

## Status calibration

- `verified` requires direct and applicable support for the exact model element.
- `supported` means useful support exists but scope, recency, or coverage is incomplete.
- `inferred` means the element follows from explicit facts and a stated reasoning step.
- `hypothesized` is a working model awaiting evidence.
- `disputed` records conflicting evidence or expert views. Preserve both sides.
- `unknown` means the available material cannot determine the element.

Do not treat many documents that repeat one copied claim as independent verification. Do not use a confidence score as a substitute for source and reasoning.

## Calibration matrix

Map each source claim to:

- object and attribute
- relationship
- action and precondition
- state or transition
- rule or invariant
- exception or counterexample

If material contains an element absent from the model, create a gap record with the source and the missing explanation. If the model predicts something that material does not support, lower its status and create a validation question.

## Expert questions

Ask narrow questions tied to a model element. Examples:

- Under what conditions is `OBJ-001` created?
- Can `OBJ-001` exist without `OBJ-002`?
- What fact remains when `ACT-001` fails after an external side effect?
- Is the transition from `pending` to `settled` legal in this exception case?
- Which jurisdictions, roles, or time windows change this rule?
- What real case does the current model fail to explain?

For each question, record which answer would add, remove, split, merge, or redefine a model element.
