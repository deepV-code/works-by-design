# work-by-design

**A product & interface design skill for AI agents.**

[简体中文](README.zh-CN.md) · [Skill entrypoint](skills/work-by-design/SKILL.md) · [Contributing](CONTRIBUTING.md)

> Design is how it works. — Steve Jobs

Understand deeply. Explore freely. Design intentionally. Refine continuously.

work-by-design helps an agent move from understanding needs to shaping product flows, interactions, visual direction, implementation, and review. It connects design decisions to the knowledge needed at each stage, while preserving the product's goals, brand, platform, and existing decisions.

## What it helps with

- Turn an uncertain request into a usable brief, alternatives, and testable assumptions.
- Organize information architecture, navigation, interaction states, and recovery paths.
- Develop layouts and visual direction, then refine typography, color, motion, and components.
- Improve an existing experience and check how changes affect established tasks.
- Hand off decisions with their scope, rationale, unresolved questions, and acceptance conditions.

## How the workflow is organized

The skill uses ten connected decision stages. They are a map for choosing the work a task needs, not a checklist that every request must complete.

| Stages | Main work |
| --- | --- |
| **S0–S1** | Define the task, people, goals, evidence, and assumptions. |
| **S2–S3** | Organize product information and entry points; design actions, states, feedback, and recovery. |
| **S4–S5** | Explore screen structure and layout; choose a visual direction that fits the product and content. |
| **S6–S7** | Validate a representative page and shared patterns; extend the chosen experience to the required screens and states. |
| **S8–S9** | Implement and integrate in the host project; review against the task and revise affected decisions. |

A new product can move from S0 toward S9. An existing product enters at the earliest unresolved decision that affects the requested change. Evidence can reopen an earlier decision and send only its dependent work back for review. The workflow supports design specifications, prototypes, implementation, or review; the request and available tools determine which deliverable is appropriate.

Knowledge is selected by platform, stage, and task. The package includes shared routes for Web, Android, and iOS/iPadOS, plus a larger Apple-specific rule base. Coverage and evidence are not equally deep across platforms. Most detailed reference material is currently written in Chinese. The documented installer targets Codex; other agent hosts may need their own packaging or discovery setup.

The reference library currently organizes 742 canonical entries across 29 rule topic files, alongside stage workflows, platform guidance, and implementation and review material. These counts describe the project's knowledge base; they are not a claim that every rule is an official platform requirement or has been validated in every environment. The router is intended to load material relevant to the current task, rather than the entire library.

## Current release: 0.2.3

The `$work-by-design` package includes the reviewed M–T craft methods, stage handoffs, knowledge-role and complete-condition authority consolidation, and scoped SwiftUI state/toolchain guidance. The selected revision is R05; the later R06 draft is not included. See [release scope](docs/RELEASE_SCOPE.md) for actual evidence and limits.

Current release: **0.2.3**. The spelling is corrected to `work-by-design`; the package also includes the intervening palette/direction comparison updates and approved typography, navigation, motion and material rule clarifications. See [release scope](docs/RELEASE_SCOPE.md).

## Time and token use

**A full product workflow can take substantial time and consume substantial model context and tokens.** The cost grows when a task spans many stages, platforms, screens, unresolved product choices, codebase exploration, prototypes, implementation, and repeated visual or interaction checks. Cost also depends on the model, the project materials available, and how many iterations are needed. There is no reliable fixed time or token estimate for every project.

The skill is organized to load relevant sections as needed; a focused edit does not require reading the entire knowledge base. To keep a task bounded:

- Name the target platform, the requested deliverable, and what is out of scope.
- Ask for a **quick first pass** on one screen, flow, stage, or decision. Request a concise handoff and stop before implementation if you only need a plan.
- Share the relevant brief, project conventions, representative screen or flow, and important constraints up front. This can reduce discovery and correction rounds.
- Reserve a full end-to-end pass for work that actually needs product strategy, architecture, visual design, implementation, and review together.
- If you have a hard time or token budget, state it and define a stopping point. Exact enforcement depends on whether the model host exposes budget controls; the skill itself does not meter usage.

For example:

```text
Use $work-by-design for a quick pass on the checkout error state only.
Use the existing product decisions, identify the main recovery issue,
and return one recommended change plus the evidence still needed.
Do not explore unrelated screens or implement it.
```

```text
Use $work-by-design for an end-to-end redesign of this mobile flow.
Cover the task model, architecture, interaction, visual direction,
implementation, and review on iOS and Android. Share a short checkpoint
after the brief and after the representative-page direction.
```

## Scope and practical limits

work-by-design provides decision guidance and a route through design knowledge. It cannot create evidence that is unavailable in the project or environment. A text-only walkthrough does not verify a rendered layout; a screenshot does not prove behavior; passing a package check does not establish usability or product quality. Real browser, simulator, device, accessibility, performance, or user validation requires the corresponding product artifacts, tools, and evidence. The skill's own instructions and visual defaults should be adapted to the host product and checked against the applicable platform guidance.

## Install in Codex

Requires Git and Python 3.10+. From a directory where you want to keep the checkout:

```sh
git clone https://github.com/deepV-code/works-by-design.git
cd works-by-design
python3 skills/work-by-design/scripts/install_skill.py
```

The installer validates the package and installs it to `~/.agents/skills/work-by-design`. It refuses to overwrite an existing destination. To install into the current project instead:

```sh
python3 skills/work-by-design/scripts/install_skill.py --destination .agents/skills/work-by-design
```

If the skill does not appear in your current session, check it in a new session. For an older installation named `modern-ios-design-skill`, see the [migration notes](docs/MIGRATION.md).

## Try it

```text
Use $work-by-design to turn this rough product idea into a brief and
compare meaningful alternatives for its main task. Identify assumptions
that could change the design.
```

```text
Use $work-by-design to improve this dashboard. Preserve the approved
business semantics, inspect the current task flow, and compare the
proposed experience against the existing one.
```

```text
Use $work-by-design to add this capability to an existing mobile app.
Decide where it belongs, cover its states, and explain what existing
tasks and shared components need to be checked.
```

The agent enters at the earliest decision affected by the task. A local correction can stay local; a new product can follow the full [S0–S9 stage workflow](skills/work-by-design/references/product-stages.md). Deliverables may be a brief, specification, prototype, implementation, or review, according to the request and available tools.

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
python3 skills/work-by-design/scripts/validate_skill.py
python3 skills/work-by-design/scripts/skill_identity.py --verify-manifest
python3 -m unittest discover -s skills/work-by-design/tests -v
```

The Python checks use the standard library. Image comparison tests require macOS and a working Swift toolchain; they are skipped on other platforms. The included Xcode probe additionally requires compatible Xcode, SDKs, and simulators.

Checks cover package structure, references, routing, source traceability, and helper behavior. They do not establish visual quality, usability, accessibility, or performance for a production product. Historical native evidence retains known failures and unrun checks; see [release scope](docs/RELEASE_SCOPE.md) and the [historical validation report](skills/work-by-design/reports/G5_FINAL_VALIDATION_REPORT.md).

## Repository layout

```text
skills/work-by-design/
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
