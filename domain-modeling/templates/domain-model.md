# Domain Model: <domain name>

- **Version:** 0.1.0
- **Status:** hypothesized
- **Modeling goal:** <what this model should explain or support>
- **Scope:** <geography, time range, product or business context>
- **Last updated:** <date>

## 01. Domain definition and boundary

### Included

- <area>

### Excluded

- <area>

### Actors and roles

- <actor or role>

### Assumptions and open questions

- [hypothesized] <assumption>
- [unknown] <question>

## 02. Core object registry

| ID | Name | Type | Definition and boundary | Identity or value criterion | Lifecycle | Evidence status |
|---|---|---|---|---|---|---|
| OBJ-001 | <name> | entity | <definition> | <criterion> | <states or none> | hypothesized |

For every core object add a positive example and a counterexample.

## 03. Object relationship matrix

| Relation ID | Source | Type | Target | Cardinality | Establishment | Termination | Evidence status |
|---|---|---|---|---|---|---|---|
| REL-001 | OBJ-001 | <verb> | OBJ-002 | <1..many> | <condition> | <condition> | hypothesized |

## 04. Domain relationship graph

```text
<source> --<semantic verb>--> <target>
```

## 05. Domain actions and contracts

### ACT-001 — <action name>

- **Actor:** <actor or role>
- **Target:** <object IDs>
- **Input:** <required inputs>
- **Authorization:** <who may attempt it>
- **Preconditions:** <what must be true>
- **Execution semantics:** <business meaning>
- **Postconditions:** <what is true after success>
- **State changes:** <from/to states>
- **Events:** <facts emitted>
- **Side effects:** <external or secondary effects>
- **Failure conditions:** <known failures>
- **Compensation:** <reversal, reconciliation, or none>
- **Idempotency:** <behavior on repeat>
- **Evidence:** <EVD IDs>
- **Status:** hypothesized

## 06. State transition model

| Transition ID | Object | From | Action | Guard | To | Failure state | Evidence status |
|---|---|---|---|---|---|---|---|
| TRN-001 | OBJ-001 | <state> | ACT-001 | <guard> | <state> | <state> | hypothesized |

## 07. Domain rules and invariants

| Rule ID | Statement | Scope | Type | Exceptions | Violation example | Evidence status |
|---|---|---|---|---|---|---|
| INV-001 | <statement> | <scope> | invariant | <exceptions> | <example> | hypothesized |

## 08. Counterexamples and exception scenarios

| ID | Target IDs | Type | Scenario | Expected behavior | Model prediction | Contradiction or gap | Proposed revision | Status |
|---|---|---|---|---|---|---|---|---|
| CEX-001 | OBJ-001 | boundary | <scenario> | <behavior> | <prediction> | <gap> | <revision> | hypothesized |

## 09. Evidence mapping

| Evidence ID | Source and locator | Observed claim | Supports | Contradicts | Status |
|---|---|---|---|---|---|
| EVD-001 | <source> | <claim> | <IDs> | <IDs> | supported |

## 10. Model gaps and unknowns

- GAP-001: <missing evidence or unexplained case>

## 11. Expert calibration questions

- Q-001 for <model ID>: <narrow question>
  - If yes: <model change>
  - If no: <model change>

## 12. Model version and revision history

| Version | Date | Target | Previous definition | Revised definition | Reason and evidence | Impacted IDs |
|---|---|---|---|---|---|---|
| 0.1.0 | <date> | <ID> | <old> | <new> | <reason> | <IDs> |
