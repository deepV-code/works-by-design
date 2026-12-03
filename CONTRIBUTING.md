# Contributing

Thanks for helping improve Works by Design. Issues and pull requests may be written in English or Chinese.

For a design issue, describe the task, target platform, relevant input, skill version, actual output, and observed problem. Include a small reproducible example when possible. Remove credentials and private product or user information before sharing artifacts.

For a rule or workflow change, explain which decision it improves, when it applies, and what downstream work it affects. Preserve conditions and exceptions. Distinguish user preferences, project defaults, platform guidance, and API requirements; cite primary sources for external factual changes.

The runtime package is in `skills/works-by-design`. Keep `SKILL.md` focused on selection and loading. Put detailed activities in the relevant stage or topic reference. Preserve the original rule snapshot and durable rule identifiers. Historical reports keep their date and evidence scope.

Run the commands in the root README after a change. When files inside the skill package change, review the diff and update the `files` and `file_count` entries in `RELEASE_MANIFEST.json` using `scripts/skill_identity.py:file_hashes`; do not change historical test outcomes. Changes to canonical rule bodies or metadata also require the existing runtime-contract review described in [maintenance](skills/works-by-design/references/maintenance.md).

Report what was actually checked. A package check or model-written specification alone does not establish product usability or visual quality. Contributions are made under the project's MIT license; identify any third-party material and its license separately.
