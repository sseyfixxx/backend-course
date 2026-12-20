#!/usr/bin/env bash
set -eu
tmp=$(mktemp -d)
cleanup() {
    rmdir -- "$tmp"
    echo 'Убрано'
}
trap cleanup EXIT
trap 'exit 130' INT
trap 'exit 143' TERM
sleep 30
