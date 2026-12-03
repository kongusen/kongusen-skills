---
name: domain-modeling
description: >
  Build and test an evidence-calibrated domain model from an unfamiliar-domain
  question, business material, or an existing model. Identify core objects,
  semantic relationships, domain actions and contracts, state transitions,
  rules, invariants, counterexamples, and evidence. Use for domain discovery,
  product and requirements analysis, architecture reasoning, knowledge
  engineering, or model review. For an isolated definition or simple fact
  lookup, answer directly without running the full workflow.
metadata:
  version: "1.0.0"
  license: "MIT"
---

# Domain Modeling Skill

## Purpose

Turn an explanation request into a model that can describe, predict, challenge, and be revised against reality. The model records:

- **Objects** and their identity, responsibility, lifecycle, and boundaries
- **Relations** with direction, meaning, cardinality, and temporal conditions
- **Actions** with actors, authorization, preconditions, postconditions, effects, and failure behavior
- **States and transitions** for objects with a lifecycle
- **Rules and invariants** that constrain valid behavior
- **Counterexamples** that test definitions and expose missing cases
- **Evidence** that separates facts, inferences, hypotheses, disputes, and unknowns

The image-based method behind this skill is simple. Do not begin with “explain this domain.” Start with a draft of the ten most important objects, map their relationships and actions with preconditions, give every core object a counterexample, then take the draft to real artifacts or experts for calibration. Use the same method to inspect and revise your own model.

## When to use it

Use this skill when the user wants to:

- learn or orient in an unfamiliar industry, product, or technical domain
- analyze business objects, workflows, or system behavior
- build a knowledge model for product, architecture, or an agent
- review whether an existing domain model explains real cases
- turn source material into a structured, testable domain model

Scale the workflow to the task. A small question may need only a scope, a few objects, and one uncertainty. A complex request should use the full workflow and the relevant references below.

## Core operating rules

1. **Model the domain, not its interface.** Do not equate database tables, screens, APIs, or one framework's classes with the domain without evidence.
2. **Prefer domain language.** Name objects and actions as practitioners do. Use technical terms only when they are themselves part of the domain.
3. **Give relations semantics.** “A relates to B” is incomplete. State direction, relation type, cardinality, dependency or ownership, and when the relation starts and ends.
4. **Treat actions as contracts.** A request is not a successful result. State actor, target, authorization, preconditions, postconditions, state changes, events, side effects, failure conditions, compensation, and idempotency where relevant.
5. **Challenge normal cases.** Every core object needs at least one counterexample. Include invalid actions, illegal transitions, exceptions, boundary cases, and definitions that look plausible but fail.
6. **Separate evidence from reasoning.** Label each important element as `verified`, `supported`, `inferred`, `hypothesized`, `disputed`, or `unknown`. Do not upgrade repeated claims into independent verification.
7. **Keep the model revisable.** Record why a definition or relation changed, what evidence caused it, and which downstream elements are affected.
8. **Do not invent evidence or expert feedback.** When source material is missing, mark the model as an initial hypothesis and list the evidence or questions needed next.

## Workflow

### Phase 0 — Set the scope

Capture the domain name, modeling goal, intended use, actors, geography and time range, included and excluded areas, adjacent domains, known context, and open questions. Mark assumptions explicitly.

Use [templates/domain-model.md](templates/domain-model.md) for the human-readable deliverable.

### Phase 1 — Identify core objects

Draft up to ten high-value objects first, then add or remove objects based on explanatory need. Do not manufacture objects to hit a fixed count. For each object record its ID, name, definition, type, identity, attributes, lifecycle, responsibility, boundary, positive example, counterexample, evidence, and verification status.

Read [references/object-modeling.md](references/object-modeling.md) when object type, identity, lifecycle, or boundary decisions are unclear. Store structured records using [templates/object-registry.yaml](templates/object-registry.yaml).

### Phase 2 — Map relationships

For every important pair, decide whether a relationship exists and state its meaning. Record source and target, relation type, direction, cardinality, establishment and termination conditions, temporal constraints, ownership or dependency, and evidence. Check for missing intermediate objects, duplicated relations, circular dependencies, and ownership conflicts.

Read [references/relationship-modeling.md](references/relationship-modeling.md) and use [templates/relationship-registry.yaml](templates/relationship-registry.yaml).

### Phase 3 — Specify domain actions

Identify meaningful business actions rather than generic CRUD. For each action, record actor, target, input, authorization, preconditions, execution semantics, postconditions, state changes, emitted events, side effects, failure conditions, compensation, idempotency, evidence, and verification status.

Read [references/action-contracts.md](references/action-contracts.md) and use [templates/action-registry.yaml](templates/action-registry.yaml).

### Phase 4 — Model state transitions

For lifecycle-bearing objects, identify initial, intermediate, terminal, exceptional, and recoverable states. For each transition record object, source state, triggering action, guard, destination state, effect, event, failure state, and evidence. Distinguish an object's domain state from the state of an execution attempt.

Read [references/state-transitions.md](references/state-transitions.md) and use [templates/state-registry.yaml](templates/state-registry.yaml).

### Phase 5 — Extract rules and invariants

Classify definitions, business rules, authorization rules, temporal rules, integrity rules, and invariants. An invariant must hold in every legal state within its stated scope. Record exceptions, a violation example, evidence, and verification status. Do not promote an implementation limitation to a domain invariant without support.

Read [references/invariants.md](references/invariants.md) and use [templates/invariant-registry.yaml](templates/invariant-registry.yaml).

### Phase 6 — Attack the model with counterexamples

Create counterexamples for object boundaries, relationships, action preconditions, state transitions, rules, and unusual or adversarial cases. For each one state the scenario, expected behavior, model prediction, contradiction, affected assumption, proposed revision, and verification status.

Read [references/counterexample-method.md](references/counterexample-method.md) and use [templates/counterexample-registry.yaml](templates/counterexample-registry.yaml).

### Phase 7 — Calibrate with real evidence

Map forms, contracts, regulations, standards, manuals, API documentation, database structures, logs, real cases, and expert statements to specific model elements. Record what each source supports and where the model has gaps. Keep evidence statements separate when one source contains multiple claims.

Read [references/evidence-validation.md](references/evidence-validation.md) and use [templates/evidence-registry.yaml](templates/evidence-registry.yaml). If no real material is available, say that calibration is pending.

### Phase 8 — Ask targeted expert questions

Turn unverified assumptions, disputed rules, and gaps into questions tied to model elements. Ask about creation conditions, optionality, failed actions, legal transitions, exceptions, and uncovered cases. Record how each possible answer would change the model. Use [templates/expert-questionnaire.md](templates/expert-questionnaire.md).

### Phase 9 — Revise and archive

Apply evidence-backed changes as additions, removals, merges, splits, redefinitions, relation changes, action changes, transition changes, or rule changes. Preserve the previous definition and record the reason, evidence, affected elements, and unresolved questions in [templates/model-changelog.md](templates/model-changelog.md).

## Verification states

Use these exact labels in human-readable and YAML outputs:

- `verified` — direct, applicable evidence supports the element
- `supported` — some evidence supports it, but coverage is incomplete
- `inferred` — derived from explicit facts and reasoning
- `hypothesized` — a working assumption awaiting evidence
- `disputed` — relevant evidence or expert views conflict
- `unknown` — currently cannot be determined

A model can be internally coherent while still being wrong or incomplete. State that limitation whenever the evidence does not justify a stronger claim.

## Output contract

A full model should contain these sections, in this order when practical:

1. Domain definition and boundary
2. Core object registry
3. Object relationship matrix and graph
4. Domain action contracts
5. State transition model
6. Rules and invariants
7. Counterexamples and exception scenarios
8. Evidence mapping and model gaps
9. Expert calibration questions
10. Model version and revision history

Use Markdown for human review and the templates in `templates/` for machine-readable records. Include IDs so that objects, relations, actions, transitions, rules, counterexamples, evidence, and revisions can refer to one another.

## Quality gate

Before presenting a model, check that:

- each core object has a domain definition, boundary, identity, example, counterexample, and evidence status
- every important relationship has direction and semantic type
- every important action has preconditions, postconditions, and failure behavior
- state transitions agree with action outcomes and do not allow illegal jumps
- rules are scoped and distinguish invariants from implementation details
- counterexamples have either been handled or left as explicit gaps
- facts, inferences, hypotheses, disputes, and unknowns are labeled separately
- claims tied to real materials cite the source record or explain why evidence is pending
- open questions and model revisions are visible
- the result does not merely restate a UI, schema, framework, or happy-path process

## Minimal mode

For a narrow request, return a compact model with:

- scope and assumptions
- three to ten core objects
- the highest-value relationships and actions
- one counterexample per core object
- evidence status and next validation questions

Do not force a full state machine or a large registry when the domain or request does not require it.
