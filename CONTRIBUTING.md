# Contributing

You can contribute code, documentation, testing, design, research, operations or community support.

1. Read the relevant repository README and [Code of Conduct](CODE_OF_CONDUCT.md).
2. Search existing work, or propose an issue with a clear problem and scope.
3. Coordinate with the issue owner or maintainers before substantial work.
4. Keep changes focused, credit sources, and include appropriate validation and documentation.
5. Open a pull request, address feedback and meet the agreed checks. Maintainers decide when it is ready to merge.

Only submit work you have the right to share. Do not add secrets or confidential community information.

## Developer Certificate of Origin

All contributions to OpenMind Labs repositories must include a sign-off on
each commit. By signing off, you certify that your contribution satisfies the
[Developer Certificate of Origin (DCO)](https://developercertificate.org/).
Read it before signing: it includes requirements about contribution rights,
the applicable open-source license and the public record of your contribution.

Use your own name and email address, matching the commit author:

```bash
git commit -s -m "docs: clarify the contribution process"
```

The `-s` flag adds a `Signed-off-by` trailer. A sign-off is not the same as
a cryptographic commit signature.

## Commit messages and releases

Use [Conventional Commits](https://www.conventionalcommits.org/), such as
`docs: clarify membership` or `feat: add project guide`. For squash merges, use
a conventional pull request title as the squash commit message. Mark breaking
changes with `!` after the type or scope, or a `BREAKING CHANGE:` footer.

Every update to `main` creates a documentation tag and GitHub release. The
first is `v0.1.0`; later releases increment the major version for a breaking
change, the minor version for `feat`, and the patch version for all other
changes, including `docs`. The highest-impact commit in the update wins.

For security issues, follow [SECURITY.md](SECURITY.md).
