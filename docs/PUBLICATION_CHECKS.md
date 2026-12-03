# Publication checks — 2026-12-03

Scope: initial public package identity, installation helpers, references, and regression tests.

| Check | Observed result |
| --- | --- |
| Structural audit | PASS; 797 source records, 742 canonical entries, 0 errors |
| Runtime text contracts | PASS; 742 rules and 981 explicit fields |
| Package manifest | PASS; all 166 managed files match |
| Skill-creator quick validation | PASS; run with the maintainer's existing validation environment |
| Existing regression suite | PASS; 83 tests, including install preservation/identity and macOS Swift image comparisons |
| Repository Markdown paths and anchors | PASS; no broken local targets found |
| Common credential patterns and original personal path patterns | No matches in publishable text; pattern scanning is not a guarantee that every possible secret format is detectable |
| Historical screenshot inspection | 8 synthetic probe screenshots inspected; historical visual failures remain recorded |
| Source snapshot | Original bytes unchanged; SHA-256 `11f89b2888ad3ccb8669bcf81977aff7c956b23feebffcc593fc11952eef41f2` |
| Original working copy | All 166 managed source files unchanged by publication preparation |

Local environment: Python 3.15.1, Darwin 27.2.0, arm64. The package scripts themselves use only the Python standard library; the optional skill-creator validator was run from an existing environment with its YAML dependency.

GitHub Actions is configured for Ubuntu and macOS. Its actual execution status is available from the repository Actions page; configuration alone does not establish that remote checks passed.

The imported evidence and rule files retain historical trailing whitespace and CSV line endings reported by `git diff --check`. They were not reformatted because source and runtime identities are byte-based. New repository-level documentation passes that whitespace check. `.gitattributes` preserves package bytes across checkout platforms.

Native app builds, simulator UI tests, real-device accessibility/interaction tests, usability studies, and cross-model design-quality evaluation were not rerun for publication. The historical native report's unresolved contrast issue and unrun checks remain open.
