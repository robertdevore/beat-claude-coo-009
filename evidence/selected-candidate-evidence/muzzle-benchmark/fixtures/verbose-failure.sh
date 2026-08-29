#!/usr/bin/env bash
set -u
for i in $(seq 1 5000); do
  printf 'failure-line-%05d lorem ipsum dolor sit amet\n' "$i"
done
printf 'FATAL: expected fixture failure\n' >&2
exit 7
