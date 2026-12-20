#!/usr/bin/env bash
if (( $# != 2 )); then echo "Использование: $0 файл число" >&2; exit 1; fi
if ! [[ $2 =~ ^[+-]?[0-9]+([.][0-9]+)?$ ]]; then exit 2; fi
echo OK
