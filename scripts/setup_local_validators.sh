#!/usr/bin/env bash
set -euo pipefail

repo_dir="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$repo_dir"

if [[ "$(uname -s)" != Linux || "$(uname -m)" != x86_64 ]]; then
  echo 'This installer currently supports Linux x86_64.' >&2
  exit 1
fi

python3 -m venv .venv
PIP_CACHE_DIR="$repo_dir/.tools/pip-cache" .venv/bin/python -m pip install --requirement requirements.txt

sdk_version=8.0.428
sdk_archive="$repo_dir/.tools/dotnet-sdk-${sdk_version}-linux-x64.tar.gz"
sdk_sha512=33212bb99a2bf003973d41106c7e8fe94208a12958ff601d4a476be379403c85a7dc9183a6ec64dfb44ded7102965be09f35add1758e68e9251bae7891d7b7bf
if [[ ! -x .tools/dotnet/dotnet ]]; then
  mkdir -p .tools/dotnet
  curl --fail --show-error --location --proto '=https' --proto-redir '=https' \
    --output "$sdk_archive" \
    "https://builds.dotnet.microsoft.com/dotnet/Sdk/${sdk_version}/dotnet-sdk-${sdk_version}-linux-x64.tar.gz"
  printf '%s  %s\n' "$sdk_sha512" "$sdk_archive" | sha512sum --check
  tar -xzf "$sdk_archive" -C .tools/dotnet
fi

export DOTNET_ROOT="$repo_dir/.tools/dotnet"
export DOTNET_CLI_HOME="$repo_dir/.tools/dotnet-home"
export NUGET_PACKAGES="$repo_dir/.tools/nuget-packages"
export DOTNET_CLI_TELEMETRY_OPTOUT=1
export DOTNET_GENERATE_ASPNET_CERTIFICATE=false
.tools/dotnet/dotnet restore tools/KqlLint/KqlLint.csproj --locked-mode
echo 'Project-local Sigma and Kusto validators are ready. Run scripts/validate_local.sh.'
