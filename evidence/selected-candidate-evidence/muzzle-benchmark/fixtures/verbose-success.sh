#!/usr/bin/env bash
set -euo pipefail
for i in $(seq 1 5000); do
  printf 'success-line-%05d lorem ipsum dolor sit amet\n' "$i"
done
