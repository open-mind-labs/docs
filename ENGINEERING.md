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
- Explain why a change is being made, not only what changed.
- Require review for changes that affect public behavior or shared infrastructure.
- Keep secrets out of source control.
- Document intentional exceptions to standards.

## Documentation

- Keep documentation close to the code it describes.
- Prefer concise Markdown and reproducible examples.
- Record decisions that are difficult to reverse.
- Update documentation when interfaces or behavior change.
- Do not place personal data, credentials or private incident details in public documentation.

## Testing and validation

The appropriate validation depends on the project. It may include unit tests, integration tests, reproducible experiments, security checks or manual review.

Projects should document how contributors run validation and which checks are required before merge or release.
