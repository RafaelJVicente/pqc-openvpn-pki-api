#!/usr/bin/env bash

# Resolve the project root independently of the working directory.
PROJECT_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"

# Project directories
export PROJECT_ROOT
export UV_ENV_FILE=.env
export BUILD_DIR="$PROJECT_ROOT/build"

# Python runtime
export PYTHONPYCACHEPREFIX="$BUILD_DIR/pycache"

# Pre-commit cache
export PRE_COMMIT_HOME="$BUILD_DIR/pre-commit"

# Initialize build directories
mkdir -p \
    "$BUILD_DIR/pycache" \
    "$BUILD_DIR/pre-commit" \
    "$BUILD_DIR/coverage" \
    "$BUILD_DIR/ruff" \
    "$BUILD_DIR/mypy"
