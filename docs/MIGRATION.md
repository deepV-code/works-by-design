# Migrating to work-by-desgin

The current skill name, display name, directory, and invocation are **work-by-desgin** / `$work-by-desgin`. Earlier installations used `modern-ios-design-skill` or `works-by-design`. The existing GitHub repository URL remains `deepV-code/works-by-design`.

1. Inspect user-level `~/.agents/skills` and project-level `.agents/skills` for the earlier names. Preserve any local adaptations and move backups outside discovery directories.
2. Compare the old installation with `skills/work-by-desgin`. Project-specific decisions belong in the host project, not an unreviewed overwrite.
3. Run `python3 skills/work-by-desgin/scripts/install_skill.py`. The default destination is `~/.agents/skills/work-by-desgin`; an existing destination is refused. Use `--destination` for project installs.
4. Move superseded old-name installations out of discovery after a successful switch, and update explicit calls to `$work-by-desgin`.
5. Check the renamed entry in a new turn/session. Installation identity does not certify every future design task.

Historical source filenames, original rule bytes, old report paths, versions and hashes remain for provenance. Do not rename the original source snapshot or rewrite historical pass/fail outcomes. See the current release scope and public export notice.
