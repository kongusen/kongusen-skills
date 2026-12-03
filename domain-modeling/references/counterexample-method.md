# Counterexample method

Use this reference to attack definitions and reveal missing states, relationships, or rules. A counterexample is a concrete scenario that the current model cannot explain cleanly, not merely a complaint that the model feels incomplete.

## Counterexample types

- **Definition** — a case that looks like an object but should be excluded, or vice versa
- **Relationship** — a claimed edge is absent, reversed, or missing an intermediate object
- **Action** — an action is attempted without a precondition, authority, or required input
- **State** — an illegal jump, unreachable state, or impossible recovery path
- **Rule** — a rule conflicts with a real or plausible case
- **Boundary** — a special jurisdiction, role, time window, failure, or scale case breaks the model

## Registry fields

```yaml
id: CEX-001
target_ids: [OBJ-001]
type: boundary
scenario: ""
expected_behavior: ""
model_prediction: ""
contradiction: ""
affected_assumption: ""
proposed_revision: ""
evidence_ids: []
verification_status: hypothesized
```

## Procedure

1. Pick a core object, relation, action, state, or rule.
2. Generate a nearby case that differs by one meaningful condition.
3. Predict what the current model says.
4. Compare that prediction with observed or expected behavior.
5. Record the contradiction and affected assumption.
6. Revise the model only when evidence supports the revision.
7. Re-run the quality gate for every affected element.

Useful prompts include:

- What looks like this object but is not one?
- What happens if the actor loses authorization between request and execution?
- What if the action succeeds externally but the local state update fails?
- Can this state be reached without the stated action?
- What happens when two actors act concurrently?
- Which jurisdiction, currency, role, or time boundary changes the rule?

Do not erase a counterexample merely because it is inconvenient. Leave it as an unresolved gap if the model cannot yet answer it.
