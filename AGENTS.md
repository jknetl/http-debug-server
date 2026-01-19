# AI agent instructions

- use python for implementation
- follow high quality coding standards
- write modular and reusable code
- use latest versions of libraries possible
- use context7 MCP if available

## Infrastructure

- Kubernetes manifests use Kustomize for configuration management
- Base manifests should be environment-agnostic
- Use overlays for environment-specific configurations
- Follow Kubernetes best practices (health checks, resource limits, proper labels)
- Ensure manifests are easily customizable (namePrefix, nameSuffix, patches)
