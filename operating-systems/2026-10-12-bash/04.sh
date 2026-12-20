#!/usr/bin/env bash
year=${1:?Укажите год}
if (( year%400==0 || (year%4==0 && year%100!=0) )); then echo високосный; else echo обычный; fi
