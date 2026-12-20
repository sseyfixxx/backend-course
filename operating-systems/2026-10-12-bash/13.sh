#!/usr/bin/env bash
factorial() {
    if (( $1<=1 )); then echo 1; else echo "$(($1 * $(factorial $(($1-1)))))"; fi
}
[[ $1 =~ ^[0-9]+$ ]] && (( $1<=20 )) || exit 1
factorial "$1"
