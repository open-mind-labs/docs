# Shared project principles

Projects under OpenMind Labs can choose their own architecture and implementation, but should follow these principles.

## Purpose and scope

- Solve a clearly defined problem.
- Keep interfaces and dependencies understandable.
- Prefer small, composable services and interoperable protocols.
- Avoid coupling projects to one cloud, model provider or infrastructure vendor without a documented reason.

## Open and collaborative

- Publish enough documentation for others to understand and contribute.
- Record important decisions in the project repository.
- Review work openly unless secrecy is required for security or privacy.
- Credit contributors and reuse source work according to its license.

## Reliability

- Make setup and validation reproducible.
- Test behavior that affects APIs, data, security or user-facing results.
- Document limitations, failure modes and operational assumptions.
- Use gradual rollout and measurable rollback plans for important changes.

## AI systems

- Measure model quality and inference behavior where practical.
- Separate model configuration, prompts and application code from sensitive infrastructure details.
- Preserve enough provenance to understand what model, configuration and data produced a result.
- Treat generated output as untrusted until validated for its intended use.
- Document model limitations, evaluation results and known risks.

## Security and privacy

- Apply least privilege and secure defaults.
- Authenticate users and authorize operations at service boundaries.
- Minimize collection and retention of personal or sensitive data.
- Treat client input and model output as untrusted; enforce access controls at service boundaries.

## Operations

- Keep configuration and deployment instructions alongside the project.
- Expose health, logs and relevant metrics without leaking secrets or personal data.
- Define ownership for incidents, maintenance and releases.
- Provide a clear maintenance and offboarding plan for public services.
