#!/usr/bin/env bash
path=${1:?Укажите путь}
for flag in e d r; do
    if test "-$flag" "$path"; then echo "$flag: да"; else echo "$flag: нет"; fi
done
