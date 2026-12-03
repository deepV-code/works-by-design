# Works by Design

**A product & interface design skill for AI agents.**

[简体中文](README.zh-CN.md) · [Skill entrypoint](skills/works-by-design/SKILL.md) · [Contributing](CONTRIBUTING.md)

> Design is how it works. — Steve Jobs

Understand deeply. Explore freely. Design intentionally. Refine continuously.

Works by Design helps an agent move from understanding needs to shaping product flows, interactions, visual direction, implementation, and review. It connects design decisions to the knowledge needed at each stage, while preserving the product's goals, brand, platform, and existing decisions.

## What it helps with

- Turn an uncertain request into a usable brief, alternatives, and testable assumptions.
- Organize information architecture, navigation, interaction states, and recovery paths.
- Develop layouts and visual direction, then refine typography, color, motion, and components.
- Improve an existing experience and check how changes affect established tasks.
- Hand off decisions with their scope, rationale, unresolved questions, and acceptance conditions.

Shared workflows cover Web, Android, and iOS/iPadOS. The specialized knowledge base is currently deepest for iOS/iPadOS; platform coverage and validation are not uniform. Most detailed reference material is currently written in Chinese.

## Install in Codex

Requires Git and Python 3.10+. From a directory where you want to keep the checkout:

```sh
git clone https://github.com/deepV-code/works-by-design.git
cd works-by-design
python3 skills/works-by-design/scripts/install_skill.py
```

The installer validates the package and installs it to `~/.agents/skills/works-by-design`. It refuses to overwrite an existing destination. To install into the current project instead:

```sh
python3 skills/works-by-design/scripts/install_skill.py --destination .agents/skills/works-by-design
```

If the skill does not appear in your current session, check it in a new session. For an older installation named `modern-ios-design-skill`, see the [migration notes](docs/MIGRATION.md).

## Try it

```text
Use $works-by-design to turn this rough product idea into a brief and
compare meaningful alternatives for its main task. Identify assumptions
that could change the design.
```

```text
Use $works-by-design to improve this dashboard. Preserve the approved
business semantics, inspect the current task flow, and compare the
proposed experience against the existing one.
```

```text
Use $works-by-design to add this capability to an existing mobile app.
Decide where it belongs, cover its states, and explain what existing
tasks and shared components need to be checked.
```

The agent enters at the earliest decision affected by the task. A local correction can stay local; a new product can follow the full [S0–S9 stage workflow](skills/works-by-design/references/product-stages.md). Deliverables may be a brief, specification, prototype, implementation, or review, according to the request and available tools.

## Design philosophy

We consider three connected dimensions throughout the work:

| Dimension | Design question |
| --- | --- |
| **Works** | Can people understand the product, accomplish their task, and recover when something goes wrong? |
| **Feels** | Do visual expression, feedback, and interaction create a clear, comfortable, purposeful experience? |
| **Evolves** | Can the experience adapt to new needs and evidence while remaining coherent? |

These dimensions guide judgment across stages. Rules retain their conditions, exceptions, and platform scope; visual direction follows the product and its users.

The opening quote comes from Steve Jobs in Rob Walker's [The Guts of a New Machine](https://designobserver.com/the-guts-of-a-new-machine/), originally published in The New York Times Magazine on November 30, 2003. Works / Feels / Evolves is this project's framing, not a quotation attributed to Jobs.

## Verify the package

From the repository root:

```sh
python3 skills/works-by-design/scripts/validate_skill.py
python3 skills/works-by-design/scripts/skill_identity.py --verify-manifest
python3 -m unittest discover -s skills/works-by-design/tests -v
```

The Python checks use the standard library. Image comparison tests require macOS and a working Swift toolchain; they are skipped on other platforms. The included Xcode probe additionally requires compatible Xcode, SDKs, and simulators.

Checks cover package structure, references, routing, source traceability, and helper behavior. They do not establish visual quality, usability, accessibility, or performance for a production product. Historical native evidence retains known failures and unrun checks; see [release scope](docs/RELEASE_SCOPE.md) and the [historical validation report](skills/works-by-design/reports/G5_FINAL_VALIDATION_REPORT.md).

## Repository layout

```text
skills/works-by-design/
  SKILL.md       Task selection and loading routes
  agents/        Display metadata
  references/    Stage activities and scoped design knowledge
  scripts/       Routing, reading, validation, and installation helpers
  assets/        Templates, schemas, and an iOS example project
  tests/         Helper and package regression tests
  source/        Original rule snapshot and provenance manifest
  reports/       Traceability and public historical evidence
docs/            Migration and release scope
```

## License and sources

Project-authored material is available under the [MIT License](LICENSE). External references, quotations, platform APIs, and third-party names remain subject to their respective rights. See [sources and attribution](THIRD_PARTY_NOTICES.md).
