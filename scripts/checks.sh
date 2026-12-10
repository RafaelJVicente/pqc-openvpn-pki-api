#!/usr/bin/env bash

set -euo pipefail

# Load the development environment.
source "$(dirname "${BASH_SOURCE[0]}")/env.sh"

cd "$PROJECT_ROOT"

run() {
    printf '\n==> %s\n' "$*"
    "$@"
}

pre_commit() {
    run uv run --locked pre-commit run --all-files
}

pre_push() {
    run uv run --locked pre-commit run --all-files --hook-stage pre-push
}

coverage() {
    run uv run --locked coverage run -m unittest discover -s tests -v
    run uv run --locked coverage report
}

audit() {
    run uv run --locked pip-audit
}

fix() {
    run uv run --locked ruff check . --fix
    run uv run --locked ruff format .
}

package() {
    rm -rf "$PROJECT_ROOT/dist"

    run uv build
    run uv run --no-project python scripts/check_package.py
}

update() {
    run uv lock --upgrade
    run uv sync --locked --dev
}

install_hooks() {
    run uv run --locked pre-commit validate-config
    run uv run --locked pre-commit install
}

usage() {
    cat <<EOF
Usage: $0 [command]

Commands:
  check       Run all pre-commit checks (default)
  push        Run all pre-push checks
  test        Run all unit and integration tests
  coverage    Run tests and generate coverage report
  audit       Audit dependencies for vulnerabilities
  fix         Automatically fix linting and formatting
  package     Build and validate distribution packages
  update      Upgrade dependencies respecting the cooldown
  install     Install Git hooks
  all         Run pre-commit, coverage and dependency audit
  help        Display this help message
EOF
}

case "${1:-check}" in
    check)
        pre_commit
        ;;
    push)
        pre_push
        ;;
    test)
        run uv run --locked python -m unittest discover -s tests -v
        ;;
    coverage)
        coverage
        ;;
    audit)
        audit
        ;;
    fix)
        fix
        ;;
    package)
        package
        ;;
    update)
        update
        ;;
    install)
        install_hooks
        ;;
    all)
        pre_commit
        coverage
        audit
        package
        ;;
    help|-h|--help)
        usage
        exit 0
        ;;
    *)
        printf 'Unknown command: %s\n\n' "$1" >&2
        usage
        exit 1
        ;;
esac

printf '\nCompleted successfully.\n'
