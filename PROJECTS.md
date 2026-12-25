# Projects

Projects in OpenMind Labs support a shared model inference and orchestration
platform that existing applications and harnesses can connect to.

## Repository catalog

The repositories exist; their project scopes and ownership can evolve through
community discussion. A repository's existence does not imply its proposed
features are implemented.

| Repository | Repository status | Purpose |
| --- | --- | --- |
| [docs](https://github.com/open-mind-labs/docs) | Existing | Community, governance, shared principles and project catalog |
| [platform](https://github.com/open-mind-labs/platform) | Existing | Deploy and operate shared infrastructure, model serving and supporting services |
| [model-orchestration](https://github.com/open-mind-labs/model-orchestration) | Existing | Provide the model API, discovery, routing and usage policies |

`platform` owns deployment and operations; `model-orchestration` owns the
client-facing model interface and orchestration. The projects should integrate
existing technologies where practical rather than build replacements for
Kubernetes, identity providers or inference engines.

An idea does not become an approved project until the community and prospective
maintainers agree to start work. Create additional repositories when there are
contributors and maintainers ready to own them.

See the [ecosystem architecture](ECOSYSTEM.md) for the proposed relationships
between these projects and the initial platform scope.

Every project should follow the [shared project principles](PROJECT-PRINCIPLES.md).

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
