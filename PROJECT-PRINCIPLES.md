# Shared project principles

Projects under OpenMind Labs can choose their own architecture and implementation, but should follow these principles.

## Design and collaboration

- Solve a clear problem using composable services and standardized APIs.
- Serve open-weight models on community-operated infrastructure, independent
  of commercial inference providers and specific clients or hosting vendors.
- Keep access, orchestration, inference and infrastructure separate; the
  control plane must not be in the inference request path.
- Document important decisions, review work openly where appropriate, credit
  contributors and respect licenses.
- Keep repository ownership and release lifecycles independent; reuse
  established open-source tools where appropriate.

## Quality and operations

- Make setup and validation reproducible; test important behavior and document
  limitations, failure modes and operational assumptions.
- Use declarative infrastructure and GitOps across supported environments.
- Define ownership for releases, incidents and maintenance; plan rollouts,
  rollbacks and service offboarding.
- Expose health and metrics without leaking secrets or personal data.

## Models, security and privacy

- Choose models based on licensing, hardware needs, performance and quality.
  Open-weight does not necessarily mean open-source.
- Measure model behavior, document limitations and preserve useful provenance.
- Treat inputs and outputs as untrusted; apply secure defaults, least privilege,
  authentication and authorization.
- Minimize collection and retention of sensitive data. Follow [Security](SECURITY.md).
