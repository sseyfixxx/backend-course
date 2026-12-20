#!/usr/bin/env bash
missing=()
for cmd in git curl jq; do command -v "$cmd" >/dev/null || missing+=("$cmd"); done
if (( ${#missing[@]} )); then printf 'Отсутствует: %s\n' "${missing[@]}" >&2; exit 127; fi
echo 'Все зависимости на месте'
