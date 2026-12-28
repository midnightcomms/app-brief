#!/usr/bin/env bash
set -euo pipefail

repo_dir="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$repo_dir"

if [[ ! -x .venv/bin/sigma || ! -x .tools/dotnet/dotnet ]]; then
  echo 'Run scripts/setup_local_validators.sh first.' >&2
  exit 1
fi

export DOTNET_ROOT="$repo_dir/.tools/dotnet"
export DOTNET_CLI_HOME="$repo_dir/.tools/dotnet-home"
export NUGET_PACKAGES="$repo_dir/.tools/nuget-packages"
export DOTNET_CLI_TELEMETRY_OPTOUT=1
export DOTNET_GENERATE_ASPNET_CERTIFICATE=false
.venv/bin/python scripts/lint.py
.tools/dotnet/dotnet run --no-restore --project tools/KqlLint/KqlLint.csproj -- generated feeds/defender
.venv/bin/sigma check --fail-on-error --fail-on-issues generated
