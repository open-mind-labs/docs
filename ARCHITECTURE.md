# Architecture

OpenMind aims to serve self-hosted, open-weight models on community-operated
infrastructure through standardized inference APIs. External applications and
harnesses own their agents, conversations, workspaces and tool execution.

The diagram and responsibilities below describe the intended architecture,
not implemented services. OpenCode, Cline and Continue are examples of
clients to test; compatibility must be verified before it is advertised.
The OpenMind Console shown in the diagram is illustrative, not an initial
repository or an implemented application.

![OpenMind's inference data plane and infrastructure control plane](images/openmind-layered-architecture.svg)

## Planes and request path

The **inference data plane** handles requests:

`Client → access → model-orchestration → model-inference → compute`

Clients use HTTPS and receive responses through the same service path. The
**infrastructure control plane** provisions resources and reconciles
deployments; Argo CD, Crossplane and Terraform are not part of the synchronous
inference request path.

See [Projects](PROJECTS.md) for the ownership of each layer. These boundaries
do not require building every component from scratch.

## Access and inference

Keycloak is the intended identity provider, configured by `access`; it should
not be assumed to provide all API key management or quota enforcement. See
[Security](SECURITY.md) for shared access and privacy expectations.

The model API targets Chat Completions, Responses and Messages contracts,
discovery and streaming, with embeddings where supported. Explicit model
selection comes first; adapters and other routing strategies require validation.
The orchestrator routes requests; it does not execute inference or agent tools.

Inference uses established engines such as vLLM or SGLang rather than a new
engine. Model and engine choices remain open. Store weights outside Git and
evaluate licensing, hardware needs, quality and performance; open-weight does
not necessarily mean open-source.

## Platform and deployment

The intended platform uses Crossplane for reusable resource APIs. Consumer
repositories own their requests; the platform owns the abstractions.

Terraform is intended for initial provisioning and bootstrap; Argo CD is
intended to reconcile versioned deployment configuration. Terraform and
Crossplane must not manage the same resource lifecycle. Separate
provider-specific provisioning from portable Kubernetes and application
configuration, and target supported bare-metal, private and cloud environments.

Each technical repository owns its deployment and operational documentation.
See [Engineering](ENGINEERING.md) and [Security](SECURITY.md).

## Initial technical roadmap

The first goal is authenticated access to one self-hosted coding model from
OpenCode. Establish Kubernetes, GitOps, Crossplane, access, model serving and
basic routing; then validate a real coding workflow, streaming and tool
calling, and measure performance and resource usage. This is a proposed goal,
not a committed schedule.
