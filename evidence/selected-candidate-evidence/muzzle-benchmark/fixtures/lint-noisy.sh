#!/usr/bin/env bash
set -euo pipefail
for i in $(seq 1 2500); do
  printf 'lint-warning-%05d: no-op static diagnostic\n' "$i"
done
