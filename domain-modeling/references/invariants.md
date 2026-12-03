# Rules and invariants

Use this reference to extract constraints without confusing domain truth with an implementation choice.

## Rule taxonomy

- **Definition rule** clarifies what a term means.
- **Business rule** governs an allowed business outcome.
- **Authorization rule** controls who may act.
- **Temporal rule** constrains order, timing, expiry, or windows.
- **Integrity rule** protects consistency between related facts.
- **Invariant** must hold in every legal state within its declared scope.

## Registry fields

```yaml
id: INV-001
statement: ""
scope: ""
rule_type: invariant
condition: ""
exceptions: []
violation_example: ""
evidence_ids: []
verification_status: hypothesized
```

## Invariant test

An invariant should be expressible as a predicate over the model. Test it against:

1. the initial state
2. every legal action
3. every legal transition
4. recovery and compensation paths
5. termination or archival states
6. known counterexamples

If a rule has exceptions, narrow its scope or classify it as a business or temporal rule. If a statement is true only because a particular database or API currently behaves that way, label it as an implementation constraint until domain evidence supports more.

## Example distinctions

- “A settlement cannot be finalized without a confirmed amount” may be an integrity invariant.
- “A settlement must be finalized within five business days” is a temporal rule.
- “Only an authorized operator may finalize a settlement” is an authorization rule.
- “The current API rejects duplicate requests” is an implementation observation until the domain contract establishes duplicate behavior.
