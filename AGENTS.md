# Repository instructions — Protobuf example

Read [README.md](README.md), `PROVENANCE.md`, and
`THIRD-PARTY-NOTICES.md` before changing the tutorial, notebook, schemas, or
generated artifacts.

## Repository purpose and boundaries

This repository is an educational, reproducible example of using Protocol
Buffers with PySpark. Keep it as an example project; do not turn it into a
shared PySparky runtime package.

## Project tracking and recovery

Use the single private organization-level GitHub Project for strategic work
across all PySparky repositories. Keep issues in their owning repositories and
add active strategic work when you have maintainer access. Contributors without
Project access should use issues in the owning repository; board access is not
required to contribute. Do not create another organization, repository, team,
or local Kanban board. Follow the [organization project-tracking policy](https://github.com/PySparky/.github/blob/main/CONTRIBUTING.md#project-tracking-and-recovery).
For substantial work, use a private workspace `TASK.md` checklist; do not
create remote issues for temporary steps.

## Example and license boundaries

- Preserve the Apache-2.0 terms for the Spark-derived notebook and the CC0-1.0
  terms for the copied `.gitignore` material.
- Keep the descriptor and generated Python module reproducible from the
  checked-in schema and pinned compiler; update their provenance hashes when
  regeneration is intentional.
- Use the documented Spark connector coordinate and synthetic data. Do not
  add production endpoints or credentials.
- Follow the existing `mise.toml` and `uv.lock`; do not add a competing
  dependency manager or package this example.
- Run the documented repository checks and license-scope checker for changes.
