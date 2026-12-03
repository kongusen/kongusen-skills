# Object modeling

Use this reference when deciding what counts as a domain object, how it is identified, and where its boundary lies.

## Object types

- **Entity** has continuity through an identity even when attributes change.
- **Value object** is defined by its attributes and is usually replaceable when the value changes.
- **Event** records something that happened and is normally immutable after publication.
- **Role** describes a responsibility or capacity held in a context. It may be held by an entity without being the entity itself.
- **Rule** constrains behavior or valid states.
- **Resource** is something that can be allocated, consumed, transferred, or controlled.

Use the type that clarifies behavior. A real domain may model one concept in more than one role across bounded contexts, so record the context instead of forcing a universal type.

## Candidate test

For each candidate, ask:

1. Does it have independent domain meaning?
2. Can practitioners point to an instance or occurrence?
3. Does it participate in an important action or relationship?
4. Does it have identity, value semantics, a lifecycle, or a durable fact?
5. Would removing it make the model unable to explain a real case?
6. Is it merely a screen, database row, API payload, or implementation detail?

A candidate can be rejected with an explicit reason. Do not add an object only to reach ten.

## Registry fields

```yaml
id: OBJ-001
name: ""
definition: ""
type: entity
identity: ""
attributes: []
lifecycle:
  has_lifecycle: false
  states: []
responsibility: ""
boundary: ""
positive_example: ""
counterexample: ""
evidence_ids: []
verification_status: hypothesized
notes: ""
```

Keep definitions affirmative and bounded. Explain what the object is, what it is responsible for, and what it excludes. Use `counterexample` for a case that looks similar but should not be classified as the object.

## Boundary questions

- Can the object exist without the neighboring object?
- Which facts belong to the object and which belong to an event or transaction?
- Is the identity stable across time, or is this a value at a point in time?
- What creates the object, and what ends or supersedes it?
- Are there different meanings in different contexts?

## Quality checks

- Every core object has an identity or value criterion.
- Lifecycle states do not replace the object definition.
- Attributes are relevant to decisions or behavior.
- Positive and negative examples agree with the boundary.
- Evidence identifies where the definition came from.
