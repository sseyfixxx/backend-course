#!/usr/bin/env bash
check_host() {
    if ping -c 1 -W 1 "$1" >/dev/null 2>&1; then echo "$1 доступен"; else echo "$1 недоступен"; fi
}
for host in localhost 127.0.0.1 ::1; do check_host "$host"; done
