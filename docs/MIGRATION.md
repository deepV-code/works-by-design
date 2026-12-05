# Migrating to work-by-design

The current name, display name, directory and invocation are **work-by-design** / `$work-by-design`. The former `work-by-desgin` identifier contained a spelling error. Earlier installations also used `modern-ios-design-skill` or `works-by-design`. The correctly spelled repository address remains `deepV-code/works-by-design`.

1. Inspect user-level `~/.agents/skills` and project-level `.agents/skills` for former names. Compare local adaptations and preserve backups outside discovery directories.
2. Run `python3 skills/work-by-design/scripts/install_skill.py`. The default destination is `~/.agents/skills/work-by-design`; an existing destination is refused. Use `--destination` for project installations.
3. After verifying the new installation, move superseded old-name installations outside discovery directories and update explicit calls to `$work-by-design`.
4. Check the corrected entry on the next turn or in a new session if the client has cached the old catalog. Installation identity is separate from product-quality validation.

Original source bytes, historical report dates, names, paths and hashes remain provenance. Package links and current installation examples use the corrected path. See [release scope](RELEASE_SCOPE.md) and [public export](../skills/work-by-design/reports/PUBLIC_EXPORT.md).
