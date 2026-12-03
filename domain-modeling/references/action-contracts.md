# Action contracts

Use this reference when describing what actors can do, under which conditions, and what remains true after success or failure.

## Contract shape

```yaml
id: ACT-001
name: ""
actor: ""
target_object_ids: []
input: []
authorization: ""
preconditions: []
execution_semantics: ""
postconditions: []
state_changes: []
emitted_events: []
side_effects: []
failure_conditions: []
compensation: ""
idempotency: ""
evidence_ids: []
verification_status: hypothesized
```

## Distinctions to preserve

- A request or command expresses intent. It does not prove completion.
- A successful action may emit an event and change state. The event is a fact about what happened, while the state is the current interpretation of the object.
- A failed action can still leave an audit record, attempt record, reservation, or compensating effect.
- Authorization answers who may attempt the action. A precondition answers what must be true before it is valid.
- A postcondition describes what must be true after the action completes successfully.

## Review questions

1. Who is the actor in this context, and what role grants authority?
2. Which object is changed, created, consumed, or referenced?
3. What must be true before execution?
4. What is the atomic business outcome?
5. What facts are emitted and what state changes occur?
6. Which side effects can happen outside the main transaction?
7. What failures are expected, and what is retryable?
8. Is a repeated request safe, rejected, or treated as a new attempt?
9. What compensation or reconciliation path exists?

Use domain verbs such as `approve`, `settle`, `freeze`, `authorize`, `revoke`, `deliver`, `consume`, or `transfer` when they describe the real business action. Avoid replacing them with `update` unless the domain itself uses that term.
