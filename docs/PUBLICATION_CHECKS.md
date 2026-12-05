# Publication checks — 2026-12-06 / work-by-design 0.2.3

Scope: correct the former `work-by-desgin` spelling across the current skill identity, invocation, package/install paths, schema URL, documentation and CI. The correctly spelled `deepV-code/works-by-design` repository address remains unchanged. Publish the intervening reviewed palette/direction and approved A/B/C runtime changes described in [release scope](RELEASE_SCOPE.md).

| Check | Observed result |
| --- | --- |
| Maintenance and public structural audits | PASS in both packages; 797 source records, 742 canonical entries, 3718 explicit fields, zero errors |
| Runtime contracts | PASS in both packages; original IDs, source bytes and historical classification retained |
| Helper regressions | 110/110 PASS for maintenance; 110/110 PASS for exported public package on macOS |
| Skill-creator validation | PASS for both corrected entrypoints |
| Repository Markdown paths/anchors | PASS; 101 Markdown files, zero broken targets |
| Current entrypoints | Corrected name in SKILL.md, UI metadata, default invocation, default installation destination, schema URL, README examples and CI paths |
| Public export | Current runtime files and canonical metadata refreshed; existing privacy-reviewed historical reports retained rather than importing local machine reports |

These local checks do not rerun product design experiments or establish equal platform depth, actual accessibility, product usability or aesthetic improvement. Remote CI results must be read from the matching GitHub Actions run. Source snapshots and historical outcomes are retained; former names in dated history or migration instructions are intentional.

The following sections retain earlier publication records. Their package links follow the corrected directory; their names, counts and evidence scopes remain historical.

---

# Publication checks — 2026-12-04 / work-by-desgin 0.2.0

Scope: publish the reviewed R05 runtime integration and migrate the skill identity, invocation, package/install paths and CI to `work-by-desgin`. The repository URL stays unchanged. No new model design experiments were run for this publication.

| Check | Observed result |
| --- | --- |
| Structural audit | PASS; 797 source records, 742 canonical entries, 3616 explicit fields, zero errors |
| Helper regression suite | PASS; 96 tests on macOS, including install preservation and image comparison helpers |
| Skill-creator validation | PASS; existing system Python and PyYAML |
| Public package manifest | PASS; 170 managed files match |
| Repository Markdown links and anchors | PASS; 101 Markdown files checked |
| Public historical reports | 58 files byte-identical to the previous Git revision; current canonical metadata and new scoped release summary are separate |
| Source snapshot | Original bytes unchanged; SHA-256 `11f89b2888ad3ccb8669bcf81977aff7c956b23feebffcc593fc11952eef41f2` |
| Machine paths and common credential patterns | No matches in 170 scanned public text files; pattern scanning is not an exhaustive secret guarantee |

Private chats, model/account logs, experiment products, local installation receipts and simulator identifiers were not added. The root installer and metadata use the new slug; old names remain only where historical provenance or the unchanged repository URL requires them. Current scoped maintenance evidence and limitations are in [release scope](RELEASE_SCOPE.md) and [the package summary](../skills/work-by-design/reports/RELEASE_VALIDATION.md).

GitHub Actions has been updated to the new package path. Remote CI results must be read from Actions; these local checks do not claim that an unobserved remote run passed. No product-quality, all-platform or human-usability guarantee follows from the package checks.

The package byte-preservation rule in `.gitattributes` was migrated to the new directory. All 170 staged payload blobs were compared against the manifest, including four CRLF CSV files. `git diff --check` still reports inherited empty `Related: ` fields and an existing extra final blank line in imported rule/contract text; those bytes are kept because runtime/source identity is recorded. Newly edited repository-level documents have no whitespace errors.

The following section is the original initial-publication record.

---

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
