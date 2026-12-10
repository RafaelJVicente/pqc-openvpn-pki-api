# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and this project adheres to [Semantic Versioning](https://semver.org/).

## [Unreleased]

## [0.1.0] - 2026-12-10

### Added

- Initial Python 3.14 project foundation with uv.
- Layered architecture inspired by Domain-Driven Design and Hexagonal Architecture.
- Pydantic-based application configuration.
- FastAPI application factory and versioned REST API.
- Application liveness endpoint.
- Responsive documentation landing page with Swagger UI and ReDoc navigation.
- Unit testing and test coverage infrastructure.
- Reusable development environment and quality-check scripts.
- Pre-commit and pre-push quality gates.
- GitHub Actions CI pipeline for quality, testing, security and packaging.
- Automated coverage reports and distribution artifacts.
- Python distribution package and resource validation.
- Dependabot integration for automated dependency updates.
- Centralized application version management.

### Security

- Seven-day dependency update cooldown.
- Reproducible dependency installation through uv.lock.
- Static security analysis using Bandit.
- Dependency vulnerability analysis using pip-audit.
- Private key detection through pre-commit hooks.
- GitHub Actions pinned to immutable commit hashes.
- Restricted GitHub Actions workflow permissions.
- Disabled API documentation and debug mode in production environments.

### Documentation

- Initial project documentation.
- Target system and cryptographic architecture.
- Feature roadmap and implementation status.
- Installation and configuration instructions.
- Proprietary licensing and copyright information.

### Limitations

- Post-quantum cryptographic operations are not yet implemented.
- Certificate authority and certificate lifecycle management are not yet available.
- OpenVPN integration and VPN client provisioning are not yet available.
- API authentication and authorization are not yet implemented.
- The application is not suitable for production deployment.