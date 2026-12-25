# Projects

Projects in OpenMind Labs support a shared model inference and orchestration
platform that existing applications and harnesses can connect to.

## Repository catalog

The six repositories exist, but their intended features are not necessarily
implemented. Technical project lifecycle stages are not yet confirmed.

| Repository | Responsibility |
| --- | --- |
| [docs](https://github.com/open-mind-labs/docs) | Community, governance, shared principles and project catalog |
| [access](https://github.com/open-mind-labs/access) | Identity, authentication, authorization, gateway and access policies |
| [model-orchestration](https://github.com/open-mind-labs/model-orchestration) | Model APIs, discovery, request routing and orchestration |
| [model-inference](https://github.com/open-mind-labs/model-inference) | Model deployment, inference engines, serving and model lifecycle |
| [platform](https://github.com/open-mind-labs/platform) | Crossplane-based platform APIs and reusable resource abstractions |
| [infrastructure](https://github.com/open-mind-labs/infrastructure) | Infrastructure provisioning, Kubernetes, GPU resources and cluster bootstrap |

Each technical repository owns its service or infrastructure configuration
and deployment manifests. See the [architecture](ARCHITECTURE.md) for the
boundaries between them.

Projects follow the [shared principles](PROJECT-PRINCIPLES.md). New projects
need community agreement and maintainers; see the [proposal process](PROJECT-PROPOSAL.md).

## Lifecycle

Projects do not need a complex process, but each stage should have clear evidence and a maintainer.

| Stage | Meaning |
| --- | --- |
| Proposed | An idea with a problem, scope and interested contributors |
| Incubating | Active work exists and one or more maintainers are accountable |
| Active | The project is maintained and used or released for its intended audience |
| Archived | The project is no longer maintained and users are directed to a clear status |

A project may stay in a stage, change direction or return to earlier work. A project should move to archived status rather than leave an ambiguous abandonment.

To propose work, use the [project proposal process](PROJECT-PROPOSAL.md).
