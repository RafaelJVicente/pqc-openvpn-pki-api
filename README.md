# PQC OpenVPN PKI API

![Python](https://img.shields.io/badge/Python-3.14-blue?logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?logo=fastapi&logoColor=white)
![Pydantic](https://img.shields.io/badge/Pydantic-v2-E92063?logo=pydantic&logoColor=white)
![uv](https://img.shields.io/badge/uv-package%20manager-DE5FE9)
![OpenVPN](https://img.shields.io/badge/OpenVPN-Community%20Edition-EA7E20?logo=openvpn&logoColor=white)
![PQC](https://img.shields.io/badge/Security-Post--Quantum-7057FF)
![Status](https://img.shields.io/badge/Status-Under%20Development-yellow)
![CI](https://github.com/RafaelJVicente/pqc-openvpn-pki-api/actions/workflows/ci.yml/badge.svg?branch=main)
![Release](https://img.shields.io/github/v/release/RafaelJVicente/pqc-openvpn-pki-api?include_prereleases)
![License](https://img.shields.io/badge/License-All%20Rights%20Reserved-red)

A REST API broker for managing Post-Quantum Cryptography (PQC) Public Key Infrastructure (PKI) and OpenVPN deployments.

The project aims to automate ML-DSA certificate lifecycle management, static VPN IP address allocation, certificate revocation and hybrid post-quantum VPN configuration through a unified REST API.

The application is designed as a lightweight control plane for OpenVPN Community Edition, enabling secure and programmable connectivity between distributed services.

> **Project status:** Under active development. Post-quantum cryptographic operations and OpenVPN integration have not yet been implemented. The application is not production-ready.

## Features

### Project Foundation — v0.1.0

- [x] Python 3.14 and uv dependency management.
- [x] Layered architecture inspired by DDD and Hexagonal Architecture.
- [x] Pydantic-based application configuration.
- [x] FastAPI application factory and versioned REST API.
- [x] Application liveness endpoint.
- [x] Documentation landing page with Swagger UI and ReDoc.
- [x] Unit testing and code quality infrastructure.
- [x] Pre-commit and pre-push quality gates.
- [x] Centralized development artifacts and reusable scripts.
- [x] GitHub Actions CI pipeline and package validation.
- [x] Automated dependency vulnerability analysis in CI.
- [x] Branch protection and initial release.

### PQC PKI Management — v0.2.0

- [ ] Secure OpenSSL execution adapter.
- [ ] Cryptographic capability discovery and validation.
- [ ] ML-DSA certificate authority management.
- [ ] Certificate Signing Request (CSR) validation.
- [ ] Post-quantum certificate issuance.
- [ ] Certificate revocation and CRL management.
- [ ] Cryptographic integration tests.

### OpenVPN Management — v0.3.0

- [ ] Static VPN IP address allocation.
- [ ] Persistent client-to-IP binding.
- [ ] OpenVPN Client Configuration Directory (CCD) management.
- [ ] X25519MLKEM768 hybrid TLS configuration.
- [ ] OpenVPN client profile generation.
- [ ] Post-quantum VPN connectivity validation.

### Client Provisioning — v0.4.0

- [ ] Persistent VPN client registry.
- [ ] Database schema and migration management.
- [ ] Client provisioning REST API.
- [ ] Certificate renewal.
- [ ] Application readiness checks.
- [ ] Consistency and recovery mechanisms.

### Security and Access Control — v0.5.0

- [ ] API authentication and authorization.
- [ ] Security audit logging.
- [ ] nftables-based network access control.
- [ ] Granular VPN client-to-client communication policies.
- [ ] Active VPN session termination.
- [ ] Comprehensive secret scanning.
- [ ] Privilege separation.

### Deployment — v0.6.0

- [ ] Docker deployment.
- [ ] LXC deployment.
- [ ] Virtual Machine deployment.
- [ ] systemd service integration.
- [ ] Backup and recovery procedures.
- [ ] Infrastructure hardening.

### Production Release — v1.0.0

- [ ] Functional integration testing.
- [ ] Cryptographic interoperability testing.
- [ ] Security validation.
- [ ] Performance and scalability evaluation.
- [ ] Operational and deployment documentation.

## Cryptographic Architecture

The project targets native post-quantum cryptographic support provided by compatible OpenSSL and OpenVPN implementations.

The proposed cryptographic policy is:

| Component | Algorithm or Mechanism |
|---|---|
| Root CA signature | ML-DSA-87 |
| Issuing CA signature | ML-DSA-65 |
| Server certificates | ML-DSA-65 |
| Client certificates | ML-DSA-65 |
| TLS key establishment | X25519MLKEM768 |
| TLS protocol | TLS 1.3 |
| TLS cipher suite | TLS_AES_256_GCM_SHA384 |
| VPN data channel | AES-256-GCM |
| Control channel protection | tls-crypt-v2 |
| Client authentication | X.509 certificates |
| Certificate revocation | X.509 CRL |

Post-quantum authentication and hybrid post-quantum key establishment are treated as independent security mechanisms:

- **ML-DSA:** Post-quantum digital signatures for certificate-based authentication.
- **X25519MLKEM768:** Hybrid key establishment combining classical elliptic-curve cryptography with ML-KEM.

Cryptographic operations are intended to be delegated to established cryptographic implementations rather than implemented directly by the application.

The proposed cryptographic configuration remains subject to compatibility and interoperability validation.

## System Architecture

The application follows a layered architecture inspired by Domain-Driven Design (DDD) and Hexagonal Architecture.

The REST API operates as the control plane, while OpenVPN provides the VPN data plane.

```mermaid
flowchart TD
    CLIENT[Administrator / External Service / CI-CD]

    subgraph CONTROL["Control Plane"]
        API[FastAPI REST Interface]
        APP[Application Services]
        DOMAIN[Domain Model]

        PKI[PKI Adapter]
        VPN[OpenVPN Adapter]
        REPO[Persistence Adapter]

        API --> APP
        APP --> DOMAIN
        APP --> PKI
        APP --> VPN
        APP --> REPO
    end

    subgraph INFRA["System Infrastructure"]
        OPENSSL[OpenSSL]
        FILES[CCD / CRL]
        DB[(Database)]
        FIREWALL[nftables]
    end

    subgraph DATA["Data Plane"]
        SERVER[OpenVPN Server]
        C1[VPN Client A]
        C2[VPN Client B]
        C3[VPN Client C]
    end

    CLIENT --> API

    PKI --> OPENSSL
    PKI --> FILES
    VPN --> FILES
    VPN --> FIREWALL
    REPO --> DB

    FILES --> SERVER
    FIREWALL --- SERVER

    SERVER --- C1
    SERVER --- C2
    SERVER --- C3
```

The diagram represents the target architecture, including components that are not yet implemented.

### VPN Network Model

The VPN is intended to provide private connectivity between distributed services rather than act as an Internet traffic proxy.

Each registered client will receive an individual certificate, persistent VPN IP address and associated network access policies.

Communication between VPN clients will be controlled through configurable access policies, while default Internet traffic will remain outside the VPN.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.14 | Programming language |
| uv | Dependency and environment management |
| FastAPI | REST API framework |
| Pydantic v2 | Data validation and serialization |
| pydantic-settings | Application configuration |
| Uvicorn | ASGI application server |
| OpenSSL 3.5+ | Post-quantum cryptographic backend (planned) |
| OpenVPN CE | VPN data plane (planned) |
| SQLite / SQLAlchemy | Persistence (planned) |
| Alembic | Database migrations (planned) |
| nftables | Network access control (planned) |
| unittest / HTTPX | Application testing |
| Ruff / mypy | Code quality and static typing |
| Bandit / pip-audit | Security and dependency analysis |
| Coverage.py | Test coverage |
| pre-commit | Git quality gates |
| GitHub Actions | Continuous Integration |
| Dependabot | Automated dependency maintenance |

## Getting Started

### Requirements

- Linux or a compatible Bash environment.
- Git.
- [uv](https://docs.astral.sh/uv/).
- Python 3.14, managed through uv.

OpenSSL and OpenVPN installations are not required to run the current application foundation.

### Installation

Clone the repository and navigate to its root directory.

Install Python and synchronize the project dependencies:

```bash
uv python install 3.14
uv sync --locked --dev
```

Initialize the development environment and install Git hooks:

```bash
source scripts/env.sh
./scripts/checks.sh install
```

Create the application configuration file:

```bash
cp .env.example .env
```

### Configuration

Application settings are managed through `pydantic-settings` using environment variables prefixed with `PQC_VPN_`.

The `.env.example` file provides the available configuration parameters and default values.

The application supports three execution environments:

| Environment | Purpose | API Documentation |
|---|---|---|
| development | Local development | Enabled |
| testing | Automated testing | Enabled |
| production | Production deployment | Disabled |

Development-specific environment variables are managed separately through `scripts/env.sh`.

### Running the Application

```bash
source scripts/env.sh

uv run --locked uvicorn \
    pqc_openvpn_pki_api.main:create_app \
    --factory \
    --host 127.0.0.1 \
    --port 8000 \
    --reload
```

The application is available at [http://127.0.0.1:8000](http://127.0.0.1:8000).

## API Documentation

| Endpoint | Description |
|---|---|
| `/` | Application landing page |
| `/docs` | Swagger UI |
| `/redoc` | ReDoc API reference |
| `/openapi.json` | OpenAPI specification |
| `/api/v1/health/live` | Application liveness |

The REST API uses `/api/v1` as its base path.

Verify that the application is running:

```bash
curl http://127.0.0.1:8000/api/v1/health/live
```

Expected response:

```json
{
    "status": "ok"
}
```

The documentation endpoints and landing page are disabled in production environments.

## Testing and Quality Assurance

The project uses Python's built-in `unittest` framework and uv-managed development tools.

A unified script provides access to the available quality checks:

| Command | Description |
|---|---|
| `./scripts/checks.sh` | Run pre-commit checks |
| `./scripts/checks.sh push` | Run pre-push checks |
| `./scripts/checks.sh test` | Run all tests |
| `./scripts/checks.sh coverage` | Run tests with coverage |
| `./scripts/checks.sh audit` | Audit dependencies |
| `./scripts/checks.sh package` | Build and validate distribution packages |
| `./scripts/checks.sh fix` | Apply linting and formatting fixes |
| `./scripts/checks.sh install` | Install Git hooks |
| `./scripts/checks.sh all` | Run complete quality validation |

The project enforces a minimum test coverage of 80%, including branch coverage.

All Python dependencies are managed through `uv` and locked through `uv.lock`.

Generated development artifacts are stored under `build/`, while distribution packages are generated under `dist/`.

## Continuous Integration

The GitHub Actions CI pipeline is designed to execute four independent validation jobs:

| Job | Responsibility |
|---|---|
| Quality | Pre-commit, Ruff, mypy and Bandit |
| Tests | Unit and integration tests with coverage enforcement |
| Security | Python dependency vulnerability analysis |
| Package | Build and validate distribution packages |

The pipeline runs on pull requests targeting `main`, changes pushed to `main` and manual workflow executions.

CI reuses the local development scripts and locked dependencies to maintain consistency between development and automated validation.

GitHub Actions dependencies are pinned to commit SHAs and maintained through Dependabot.

Coverage reports and distribution packages are published as workflow artifacts.

## Security

Security is a primary architectural consideration of the project.

The project targets the following security principles:

- Cryptographic operations delegated to established cryptographic implementations.
- Least privilege execution and privilege separation.
- Client-side private key generation through CSR-based certificate issuance.
- Offline root certificate authorities where practical.
- Explicit input validation and restricted subprocess execution.
- Secure certificate lifecycle and revocation management.
- Reproducible dependency management.
- Granular network access control.
- Security audit logging.

Production private keys, credentials, authentication tokens, VPN profiles and sensitive runtime configurations must never be committed to the repository.

The application is currently under development and must not be exposed directly to untrusted networks or considered suitable for production deployments.

## References

- [NIST FIPS 203 — Module-Lattice-Based Key-Encapsulation Mechanism Standard](https://csrc.nist.gov/pubs/fips/203/final)
- [NIST FIPS 204 — Module-Lattice-Based Digital Signature Standard](https://csrc.nist.gov/pubs/fips/204/final)
- [RFC 8446 — Transport Layer Security 1.3](https://www.rfc-editor.org/rfc/rfc8446)
- [RFC 5280 — Internet X.509 PKI Certificate and CRL Profile](https://www.rfc-editor.org/rfc/rfc5280)
- [OpenSSL Documentation](https://docs.openssl.org/)
- [OpenVPN Community Edition](https://openvpn.net/community/)
- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [uv Documentation](https://docs.astral.sh/uv/)

## License

Copyright © 2026 Rafael J. Vicente. All rights reserved.

This software and its associated documentation are proprietary.

No permission is granted to use, reproduce, modify, distribute, sublicense or commercially exploit this software, in whole or in part, without the prior written permission of the copyright holder, except as permitted by applicable law or the terms of the hosting platform.

Third-party dependencies remain subject to their respective licenses.

## Author

**Rafael J. Vicente, PhD**

Software and Network Architecture · Quantum-Safe Communications · Cybersecurity