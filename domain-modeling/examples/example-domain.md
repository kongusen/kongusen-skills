# Example domain model: claims settlement

This example is intentionally small. It shows how the method separates a claim, an assessment, a settlement instruction, and a payment event instead of treating a portal screen or API call as the domain itself.

- **Version:** 0.2.0
- **Model status:** supported with open gaps
- **Goal:** explain how a valid insurance claim becomes a settled payment
- **Scope:** retail property claims, one insurer, current operating procedure
- **Out of scope:** underwriting, reinsurance, and accounting ledger design

## 01. Domain definition and boundary

The domain covers claim intake, coverage assessment, approval, settlement instruction, payment execution, and reconciliation. A payment API is evidence about an action or event, not automatically a domain object.

Assumption: a claim can be revised after initial intake while retaining its identity.

## 02. Core object registry

| ID | Name | Type | Definition and boundary | Identity | Lifecycle | Status |
|---|---|---|---|---|---|---|
| OBJ-001 | Claim | entity | A request for indemnification tied to an insured loss. It excludes a mere notification with no asserted loss. | claim number | opened → assessed → approved/rejected → closed | supported |
| OBJ-002 | Policy | entity | The contract whose coverage terms govern whether a claim is eligible. | policy number and version | active → expired/cancelled | supported |
| OBJ-003 | Coverage assessment | entity | A documented determination of covered loss, exclusions, and payable amount. | assessment ID | draft → reviewed → final | supported |
| OBJ-004 | Settlement instruction | entity | An authorized instruction to pay a stated beneficiary and amount. | instruction ID | prepared → authorized → submitted → completed/failed | hypothesized |
| OBJ-005 | Payment | event | A recorded fact that funds were accepted by the payment rail. It is not identical to a payment request. | payment reference | immutable fact | supported |
| OBJ-006 | Beneficiary | entity | The party entitled to receive the settlement under the claim decision. | beneficiary identity | nominated → verified → changed | inferred |

### Counterexamples

- A customer inquiry without a claimed loss is not a `Claim`.
- A draft assessment is not a final payable decision.
- A payment request that the rail rejected is not a `Payment` event.

## 03. Object relationship matrix

| ID | Source | Type | Target | Cardinality | Establishment | Termination | Status |
|---|---|---|---|---|---|---|---|
| REL-001 | OBJ-001 | references | OBJ-002 | claim many → policy one | claim intake identifies a policy | claim closed or policy reference corrected | supported |
| REL-002 | OBJ-001 | has_assessment | OBJ-003 | claim one → assessment many | assessment is created for the claim | assessment superseded or claim closed | inferred |
| REL-003 | OBJ-003 | authorizes | OBJ-004 | assessment one → instruction many | final assessment authorizes an instruction within its amount | instruction cancelled or completed | hypothesized |
| REL-004 | OBJ-004 | names | OBJ-006 | instruction one → beneficiary one or more | beneficiary is verified | instruction replaced | supported |
| REL-005 | OBJ-004 | produces | OBJ-005 | instruction one → payment zero or many | payment rail accepts funds | immutable after recording | supported |

## 04. Domain relationship graph

```text
Policy --governs--> Claim
Claim --has_assessment--> Coverage assessment
Coverage assessment --authorizes--> Settlement instruction
Settlement instruction --names--> Beneficiary
Settlement instruction --produces--> Payment event
```

## 05. Domain actions and contracts

### ACT-001 — finalize assessment

- **Actor:** authorized claims assessor
- **Target:** `OBJ-003`
- **Preconditions:** policy is identified, required evidence is present, assessment is reviewed
- **Postconditions:** assessment is final and contains a payable amount or an explicit rejection
- **State changes:** `draft/reviewed → final`
- **Failure conditions:** missing evidence, conflicting coverage terms, assessor lacks authority
- **Idempotency:** repeating the same finalization with the same version returns the existing final assessment
- **Status:** supported

### ACT-002 — submit settlement instruction

- **Actor:** authorized settlement operator
- **Target:** `OBJ-004`
- **Preconditions:** final assessment authorizes the amount, beneficiary is verified, instruction is not already completed
- **Postconditions:** instruction is submitted to the payment rail or records a durable failure
- **State changes:** `authorized → submitted` or `authorized → failed`
- **Events:** `SettlementInstructionSubmitted` or `SettlementInstructionFailed`
- **Side effects:** external payment request
- **Compensation:** reconciliation or cancellation, depending on rail outcome
- **Status:** hypothesized

## 06. State transition model

| ID | Object | From | Action | Guard | To | Failure state | Status |
|---|---|---|---|---|---|---|---|
| TRN-001 | OBJ-003 | reviewed | ACT-001 | required evidence present | final | reviewed | supported |
| TRN-002 | OBJ-004 | authorized | ACT-002 | beneficiary verified | submitted | failed | hypothesized |
| TRN-003 | OBJ-004 | submitted | payment rail result | accepted | completed | failed | supported |

## 07. Domain rules and invariants

| ID | Statement | Scope | Type | Exception | Violation example | Status |
|---|---|---|---|---|---|---|
| INV-001 | A settlement instruction cannot exceed the final payable amount of its assessment. | one claim settlement | integrity rule | approved supplemental assessment | instruction amount is higher than assessment | supported |
| INV-002 | A payment event is recorded only when the rail confirms acceptance. | payment recording | invariant | rail-specific pending event may be separate | rejected request recorded as payment | supported |
| INV-003 | Only an authorized role can finalize an assessment. | assessment workflow | authorization rule | delegated authority | unapproved user finalizes | supported |

## 08. Counterexamples and exception scenarios

| ID | Target IDs | Type | Scenario | Expected behavior | Model prediction | Gap or revision | Status |
|---|---|---|---|---|---|---|---|
| CEX-001 | OBJ-004, OBJ-005 | action | rail accepts the payment but the local callback times out | payment event remains discoverable through reconciliation | current draft may leave instruction `submitted` indefinitely | add reconciliation action and recoverable state | hypothesized |
| CEX-002 | OBJ-001, OBJ-003 | boundary | policy version changes after claim intake | assessment uses the applicable policy version for the loss date | model must preserve policy version | make policy version an explicit relation attribute | supported |
| CEX-003 | OBJ-006, OBJ-004 | definition | beneficiary is a repair vendor paid directly | beneficiary remains a party entitled to settlement, regardless of party type | no contradiction | keep role-based definition | inferred |

## 09. Evidence mapping

| ID | Source and locator | Observed claim | Supports | Contradicts | Status |
|---|---|---|---|---|---|
| EVD-001 | claims procedure v3, section 4 | final assessment is required before settlement instruction | OBJ-003, ACT-002, INV-001 | — | supported |
| EVD-002 | payment rail callback contract, event `accepted` | acceptance is the signal that funds entered the rail | OBJ-005, INV-002 | — | supported |
| EVD-003 | operations interview, 2026-11-18 | callback failures are reconciled manually | CEX-001 | — | supported |

## 10. Model gaps and unknowns

- GAP-001: whether an instruction can be split into multiple payments.
- GAP-002: whether a pending rail response is a domain state or only an execution-attempt state.
- GAP-003: which policy version is authoritative when a claim spans endorsements.

## 11. Expert calibration questions

- Q-001 for `OBJ-004`: Can one authorized instruction produce more than one payment event? If yes, add a payment allocation object or explicit partial-payment relation.
- Q-002 for `TRN-002`: Is a callback timeout a recoverable state, or should reconciliation create a separate attempt object?
- Q-003 for `INV-001`: Are supplemental assessments allowed after an instruction is submitted? If yes, define the amendment action and its guard.

## 12. Model version and revision history

| Version | Target | Change | Evidence |
|---|---|---|---|
| 0.1.0 | initial model | added claim, policy, assessment, instruction, payment, and beneficiary | initial procedure draft |
| 0.2.0 | `CEX-001` | added reconciliation gap after rail acceptance and local timeout | `EVD-003` |
