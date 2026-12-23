# Contributing

You can contribute code, documentation, testing, design, research, operations or community support.

1. Read the relevant repository README and [Code of Conduct](CODE_OF_CONDUCT.md).
2. Find an open issue or propose one with a clear problem and scope.
3. Coordinate with the issue owner or project maintainers.
4. Keep changes focused and document important decisions.
5. Open a pull request and respond to review feedback.

Only submit work you have the right to share. Do not add secrets or confidential community information.

## Preparing a contribution

- Read the project's README and contribution documentation.
- Search existing issues, discussions and pull requests.
- State the problem and intended result before large changes.
- Keep pull requests focused and explain trade-offs.
- Include tests or reproducible validation for behavior changes.
- Update documentation when behavior or interfaces change.
- Credit sources and collaborators appropriately.

## Commit messages and releases

Use [Conventional Commits](https://www.conventionalcommits.org/), such as
`docs: clarify membership` or `feat: add project guide`. For squash merges, use
a conventional pull request title as the squash commit message. Mark breaking
changes with `!` after the type or scope, or a `BREAKING CHANGE:` footer.

Every update to `main` creates a documentation tag and GitHub release. The
first is `v0.1.0`; later releases increment the major version for a breaking
change, the minor version for `feat`, and the patch version for all other
changes, including `docs`. The highest-impact commit in the update wins.

## Review

The project maintainers decide when a change is ready for merge. Review feedback should concern correctness, maintainability, security, privacy and the project's goals.

Contributions are complete when they meet the agreed scope, pass the required checks and include relevant documentation or follow-up work.

For security issues, follow [SECURITY.md](SECURITY.md).
