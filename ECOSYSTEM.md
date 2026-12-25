# Proposed ecosystem architecture

OpenMind Labs aims to provide community-operated model inference and
orchestration through a unified API. Existing applications and harnesses can
connect to OpenMind to use models for coding, reasoning and other tasks.
OpenMind serves models; the client owns its agent workflow and tool execution.

This architecture is a starting point for community discussion, not an
approved implementation or a commitment to create every repository.

## How the pieces fit together

```mermaid
%%{init: {"block": {"padding": 24}}}%%
block-beta
    columns 1
    block:ClientLayer["Client layer"]
        columns 3
        OpenCode["OpenCode"] Harnesses["Compatible harnesses"] Apps["Apps and API clients"]
    end
    block:AccessLayer["Access layer"]
        columns 3
        Gateway["Unified API"] Identity["Authentication"] Quotas["Usage and quotas"]
    end
    block:OrchestrationLayer["Model orchestration layer"]
        columns 3
        Discovery["Model discovery"] Routing["Model selection and routing"] Policies["Usage policies"]
    end
    block:InferenceLayer["Inference layer"]
        columns 3
        Coding["Coding models"] Reasoning["Reasoning models"] General["General models"]
    end
    block:InfrastructureLayer["Infrastructure layer"]
        columns 3
        Kubernetes["Kubernetes"] GPUs["GPU nodes"] Networking["Networking"]
        Storage["Storage"] Security["Security"] Observability["Observability"]
    end

    ClientLayer --> AccessLayer --> OrchestrationLayer --> InferenceLayer --> InfrastructureLayer

    style ClientLayer fill:#f8f9fa,stroke:#d8dee4,color:#24292f
    style AccessLayer fill:#eef1f6,stroke:#d8dee4,color:#24292f
    style OrchestrationLayer fill:#f3f0fa,stroke:#ded8eb,color:#24292f
    style InferenceLayer fill:#eff7f1,stroke:#d7e5da,color:#24292f
    style InfrastructureLayer fill:#f8f9fa,stroke:#d8dee4,color:#24292f
    classDef component fill:#ffffff,stroke:#d8dee4,color:#24292f
    class OpenCode,Harnesses,Apps,Gateway,Identity,Quotas,Discovery,Routing,Policies,Coding,Reasoning,General,Kubernetes,GPUs,Networking,Storage,Security,Observability component
```

The `model-orchestration` repository is intended to provide the model API,
discovery, routing and usage policies. The `platform` repository integrates and
operates the infrastructure, model serving and supporting services. The diagram describes
responsibilities, not a claim that every capability is implemented.

OpenMind targets an authenticated OpenAI-compatible API so existing clients
can connect without a dedicated OpenMind integration. Compatibility depends on
the endpoints and capabilities implemented by both sides; it must be verified
with each client rather than assumed. OpenCode is a concrete client to test.

## Platform scope

The `platform` repository is the integration and deployment layer,
not necessarily the implementation of every service. It may contain:

- Infrastructure provisioning and environment configuration.
- Local development and cluster bootstrap instructions.
- Deployment configuration for networking, storage and GPU resources.
- Integration of model serving, the model API and identity services.
- Secrets integration, observability and operational guidance.
- Validation, deployment automation and architecture decisions.

The platform should reuse suitable existing tools where practical. It is not
intended to build its own Kubernetes distribution, identity provider or
inference engine. Credentials, sensitive configuration and private operational
information must remain outside public repositories.

## Possible technologies

These are candidates for evaluation, not adopted standards:

| Need | Examples |
| --- | --- |
| Provisioning and configuration | Terraform, Ansible |
| Workload orchestration and GPUs | Kubernetes, NVIDIA GPU Operator |
| Deployment | Argo CD, Flux |
| Model serving and gateway | vLLM, SGLang, LiteLLM |
| Identity and secrets | Keycloak, OpenID Connect, External Secrets, Vault |
| Observability | Prometheus, Grafana, OpenTelemetry |
| Network and policy controls | Cilium, Kyverno |

Technology, language, protocol and license choices should be discussed and
recorded in the relevant project repositories before adoption.

## Getting started

A useful initial target is a reproducible setup that serves one coding model
through an authenticated OpenAI-compatible API. Validate the API directly and
with OpenCode, including the streaming and tool-calling behavior the client
requires. Measure inference performance, GPU utilization and user consumption.
Contributors should be able to work on and validate components locally where
practical, without waiting for shared GPU servers or a specific hosting
provider.

Before implementation grows, prospective maintainers should agree on the
platform's scope and non-goals, document major decisions, identify initial
issues and describe how to contribute. The
[project proposal process](PROJECT-PROPOSAL.md) and
[shared project principles](PROJECT-PRINCIPLES.md) apply.
