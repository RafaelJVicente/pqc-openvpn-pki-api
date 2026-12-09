#!/usr/bin/env bash

set -euo pipefail

# Load the development environment.
source "$(dirname "${BASH_SOURCE[0]}")/env.sh"

cd "$PROJECT_ROOT"

uv run pre-commit run --all-files
uv run pre-commit run --all-files --hook-stage pre-push
