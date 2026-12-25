# Engineering baseline

OpenMind Labs projects should be independently owned but remain easy to understand and maintain across the ecosystem.

## Repository essentials

Each project repository should include:

- A README describing the problem, scope and current status
- Setup and validation instructions
- Contribution guidance
- License and dependency information
- A security reporting contact
- Architecture or design notes for consequential decisions

## Source control

- Use focused commits and pull requests.
- Use [Conventional Commits](https://www.conventionalcommits.org/) for commit messages.
- Sign off each commit under the [Developer Certificate of Origin](CONTRIBUTING.md#developer-certificate-of-origin).
- Explain changes and require review for public behavior or shared infrastructure.
- Keep secrets out of source control and document intentional exceptions.

## Documentation

Keep concise documentation and reproducible examples close to the code. Record
significant decisions and update docs when behavior or interfaces change. Do not
include secrets, personal data or private incident details in public docs.

## Deployment and ownership

Each technical repository owns its deployment manifests, configuration and
independent releases; `docs` has no runtime deployment. Document defaults,
health checks, validation, rollback and operational ownership.

Argo CD is intended to reconcile deployments. Terraform owns bootstrap
resources; Crossplane owns explicitly delegated resources. Never let both
manage the same resource lifecycle. See [Architecture](ARCHITECTURE.md) and
[Projects](PROJECTS.md) for boundaries.

## Testing and validation

The appropriate validation depends on the project. It may include unit tests, integration tests, reproducible experiments, security checks or manual review.

Projects should document how contributors run validation and which checks are required before merge or release.

For model-serving changes, validate API compatibility, streaming, tool
calling, model quality and performance as appropriate. Verify each client
integration before advertising support.
