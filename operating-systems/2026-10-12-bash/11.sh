#!/usr/bin/env bash
is_even() { (( $1%2 == 0 )); }
for ((i=1;i<=20;i++)); do if is_even "$i"; then echo "$i"; fi; done
