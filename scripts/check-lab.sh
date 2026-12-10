#!/usr/bin/env bash
# Confirms the lab environment has every tool the program uses.
set -uo pipefail

missing=0
check() {
  local label="$1"; shift
  if out="$("$@" 2>&1 | head -n 1)"; then
    printf '  [ok]      %-12s %s\n' "$label" "$out"
  else
    printf '  [missing] %-12s\n' "$label"
    missing=$((missing + 1))
  fi
}

echo "KoreDivizion DevOps Academy — lab environment check"
echo
check "OS"         bash -c 'grep PRETTY_NAME /etc/os-release | cut -d= -f2 | tr -d "\""'
check "git"        git --version
check "gh"         gh --version
check "python"     python3 --version
check "pytest"     python3 -m pytest --version
check "ansible"    ansible --version
check "docker"     docker --version
check "terraform"  terraform version
check "kubectl"    kubectl version --client
check "helm"       helm version --short
check "kind"       kind version
check "aws"        aws --version
check "dig"        dig -v
check "shellcheck" shellcheck --version

echo
if [ "$missing" -eq 0 ]; then
  echo "Everything is installed. You're ready for the labs."
else
  echo "$missing tool(s) missing. Rebuild the codespace (Command Palette > Codespaces: Rebuild Container)."
  exit 1
fi
