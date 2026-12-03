# Relationship modeling

Use this reference when mapping how objects depend on, own, reference, produce, consume, control, or participate in one another.

## Relationship vocabulary

Choose a semantic verb that a domain practitioner could recognize. Common types include:

`owns`, `contains`, `belongs_to`, `references`, `depends_on`, `produces`, `consumes`, `controls`, `participates_in`, `authorizes`, `constrains`, and `derived_from`.

Use a different verb when the domain requires one. Avoid an untyped “related to” edge.

## Registry fields

```yaml
id: REL-001
source_object: OBJ-001
target_object: OBJ-002
type: owns
direction: source_to_target
cardinality:
  source: one
  target: many
establishment_condition: ""
termination_condition: ""
temporal_constraint: ""
ownership_or_dependency: ""
evidence_ids: []
verification_status: hypothesized
notes: ""
```

State whether the edge is structural, transactional, causal, or temporal. A relationship can be valid at one time and absent at another, so record the establishment and termination conditions when relevant.

## Matrix review

For each non-empty cell in the relationship matrix, answer:

- What is the direction?
- What does the source do or mean in relation to the target?
- What is the cardinality on both ends?
- Is one object dependent on the other for existence or only for an action?
- Does the relation carry ownership, authorization, responsibility, or provenance?
- Which action creates, changes, or ends it?
- Which evidence supports it?

## Graph checks

- A claimed ownership cycle may indicate a missing aggregate, an incorrect verb, or a genuine reciprocal responsibility that needs explicit wording.
- A many-to-many relation often requires a meaningful intermediate object or event.
- A relation that has no establishing action may be a definition or assumption rather than a runtime fact.
- A relation whose termination is undefined may hide an unmodeled lifecycle or revocation path.
- Do not infer causation from co-occurrence alone.
