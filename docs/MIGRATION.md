# Migrating from modern-ios-design-skill

The public project is named **Works by Design**. The installable skill identifier and directory are `works-by-design`; the invocation is `$works-by-design`.

1. Locate existing copies in user-level and project-level skill directories. Keep a backup outside skill-discovery directories if the earlier version is still needed.
2. Inspect differences between the old copy and `skills/works-by-design`, especially any local adaptations. Preserve project-specific decisions in the host project's configuration or instructions.
3. Run `python3 skills/works-by-design/scripts/install_skill.py`. It installs to a new destination and refuses to overwrite an existing `works-by-design` directory.
4. Remove the earlier copy from discovery when ready to switch, so that two differently named skills with overlapping descriptions are not both selected. Update explicit calls and host documentation to `$works-by-design`.
5. Check discovery in a new session and run a representative task in the target environment. Installation success alone does not verify model behavior.

The publication task does not modify or uninstall existing local copies. Historical reports, source file names, and hashes retain their prior identity. The new package manifest describes the public package only; it makes no claim about the identity of a previously installed copy.
