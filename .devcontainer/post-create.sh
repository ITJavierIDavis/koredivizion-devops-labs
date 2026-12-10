#!/usr/bin/env bash
# Installs the extra lab tools that are not covered by dev container features.
set -euo pipefail

echo "Installing Linux and networking practice tools..."
sudo apt-get update -y
sudo apt-get install -y --no-install-recommends \
  dnsutils iputils-ping traceroute net-tools iproute2 netcat-openbsd \
  tree jq less vim nano htop lsof cron logrotate shellcheck openssh-client

echo "Installing Python lab packages (pytest, Ansible)..."
python3 -m pip install --user --upgrade pip
python3 -m pip install --user pytest ansible-core

echo "Installing kind (local Kubernetes clusters in Docker)..."
KIND_VERSION="$(curl -fsSL https://api.github.com/repos/kubernetes-sigs/kind/releases/latest | jq -r .tag_name || true)"
if [ -z "${KIND_VERSION}" ] || [ "${KIND_VERSION}" = "null" ]; then KIND_VERSION="v0.29.0"; fi
ARCH="$(dpkg --print-architecture)"
curl -fsSLo /tmp/kind "https://kind.sigs.k8s.io/dl/${KIND_VERSION}/kind-linux-${ARCH}"
sudo install -m 0755 /tmp/kind /usr/local/bin/kind
rm -f /tmp/kind

echo
echo "Lab ready. Run: bash scripts/check-lab.sh"
