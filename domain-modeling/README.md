# domain-modeling

`domain-modeling` is an independent Agent Skill for turning “explain this domain” requests into evidence-calibrated, testable models. It follows the method shown in the source image: identify the core objects, map relationships and actions with preconditions, challenge each object with a counterexample, then calibrate the draft against real material or domain experts.

## Package contents

```text
domain-modeling/
├── SKILL.md
├── README.md
├── agents/
│   └── openai.yaml
├── references/
│   ├── object-modeling.md
│   ├── relationship-modeling.md
│   ├── action-contracts.md
│   ├── state-transitions.md
│   ├── invariants.md
│   ├── counterexample-method.md
│   └── evidence-validation.md
├── templates/
│   ├── domain-model.md
│   ├── object-registry.yaml
│   ├── relationship-registry.yaml
│   ├── action-registry.yaml
│   ├── state-registry.yaml
│   ├── invariant-registry.yaml
│   ├── counterexample-registry.yaml
│   ├── evidence-registry.yaml
│   ├── expert-questionnaire.md
│   └── model-changelog.md
├── examples/
│   └── example-domain.md
└── scripts/
    └── validate_package.py
```

## Installation

Copy the `domain-modeling` directory into the skills directory used by the Agent Skills client. The package has no runtime service dependency. `agents/openai.yaml` supplies optional UI metadata and keeps implicit invocation enabled.

## Invocation

Use an explicit prompt such as:

> Use `$domain-modeling` to model the claims settlement domain. Start with the core objects, semantic relationships, action contracts, state transitions, invariants, counterexamples, and evidence gaps. Mark every element with a verification status.

For a simple term definition, answer directly. For a complex domain, load only the references needed by the current phase.

## Design commitments

- **Progressive disclosure** keeps the entrypoint usable while detailed methods live in references.
- **Structured output** supports both Markdown review and YAML processing.
- **Counterexample-driven modeling** tests boundaries instead of describing only the happy path.
- **Evidence calibration** distinguishes verified facts from inference and hypothesis.
- **Model evolution** preserves revision history rather than silently changing definitions.

## Validation

Run the bundled validator from the package directory:

```text
python3 scripts/validate_package.py .
```

It checks `SKILL.md` frontmatter, parses every YAML file, and verifies that relative Markdown links point to files inside the package. The standard Skill Creator validator can also be run against this directory with `quick_validate.py`.
