#!/usr/bin/env bash
case "$1" in
5) echo отлично;; 4) echo хорошо;; 3) echo удовлетворительно;; 1|2) echo плохо;; *) echo 'неверная оценка';; esac
