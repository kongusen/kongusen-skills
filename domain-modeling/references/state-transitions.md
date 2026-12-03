# State transitions

Use this reference for objects with a meaningful lifecycle. Do not force a state machine onto a value object or a static definition.

## State categories

- **Initial** — the first legal state after creation
- **Intermediate** — a state in which work, review, or waiting can continue
- **Terminal** — a state from which the object cannot continue within the model
- **Exceptional** — an error, hold, rejection, or dispute state
- **Recoverable** — an exceptional state with a defined path back to a valid flow

## Transition fields

```yaml
id: TRN-001
object: OBJ-001
from_state: ""
action: ACT-001
guard: ""
to_state: ""
effect: ""
event: ""
failure_state: ""
evidence_ids: []
verification_status: hypothesized
```

## State table review

For every state ask:

- How is it entered?
- Which actions are allowed?
- Which actions are prohibited?
- How is it exited?
- Can it be reached from the initial state?
- Can it persist indefinitely, and is that intended?
- Is it a domain state or only an execution-attempt state?

For every transition ask:

- Is the action authorized?
- Is the guard explicit?
- Does the destination state agree with the action postcondition?
- What happens when the guard fails?
- Is the transition idempotent or repeatable?
- Is there a recovery or reconciliation path?

A state graph that contains unreachable states, illegal jumps, or an unbounded non-terminal state indicates a gap or an incorrect assumption. Record the issue as a counterexample or open question instead of silently filling it in.
