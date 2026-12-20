#!/usr/bin/env bash
die() { echo "ОШИБКА: $*" >&2; exit 1; }
[[ $# == 1 && -r $1 ]] || die "нет доступа к ${1:-файлу}"
echo OK
