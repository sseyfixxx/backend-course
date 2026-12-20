#!/usr/bin/env bash
if (( $# == 0 )); then echo "${1:-Гость}"; else echo "${1:-Незнакомец}"; fi
( : "${1:?Имя обязательно}" )
