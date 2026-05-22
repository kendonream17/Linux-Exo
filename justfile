export NIX_CONFIG := "extra-experimental-features = nix-command flakes"

default: lint fmt
all: lint fmt check

fmt:
    treefmt || nix fmt

lint:
    uv run ruff check --fix

test:
    uv run pytest src

check:
    uv run basedpyright --project pyproject.toml

check-linux:
    uv run basedpyright --pythonplatform Linux

test-linux-core:
    uv run pytest src/nexus/shared src/nexus/utils src/nexus/api -m "not slow"

sync:
    uv sync --all-packages

sync-linux-cpu:
    uv sync --extra mlx-cpu --dev

sync-clean:
    uv sync --all-packages --force-reinstall --no-cache

rust-rebuild:
    PYO3_PYTHON="$(uv run python -c 'import sys; print(sys.executable)')" cargo run --bin stub_gen
    uv sync --reinstall-package nexus_pyo3_bindings

build-dashboard:
    #!/usr/bin/env bash
    pushd dashboard
    npm install
    npm run build
    popd

package: build-dashboard
    uv run pyinstaller packaging/pyinstaller/nexus.spec
    rm -rf build

clean:
    rm -rf **/__pycache__
    rm -rf target/
    rm -rf .venv
    rm -rf dashboard/node_modules
    rm -rf dashboard/.svelte-kit
    rm -rf dashboard/build
