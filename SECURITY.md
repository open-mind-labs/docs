# Security

Report suspected security issues privately to the maintainers of the affected project. Do not publish an exploit or private details in a public issue.

Include the affected component, what you observed, the possible impact and any safe reproduction steps.

Project maintainers should acknowledge reports, investigate, coordinate a fix and disclose responsibly.

## Shared expectations

- Use the least privilege necessary.
- Do not commit passwords, tokens or private keys.
- Pin and review dependencies and build artifacts where practical.
- Use independent review for sensitive changes.
- Consider authentication, authorization, isolation and data handling in every externally usable service.
- Keep private infrastructure configuration and incident information outside public repositories.
- Protect tenant boundaries and service-to-service traffic; apply rate limits and quota controls appropriate to shared inference.
- Give API keys an owner, expiration and revocation path; store credentials securely.
- Minimize collection and retention of user data. Do not log prompts or model responses by default.
