#!/usr/bin/env bash
n=${1:?Укажите целое число}
if (( n > 0 )); then echo положительное; elif (( n < 0 )); then echo отрицательное; else echo ноль; fi
