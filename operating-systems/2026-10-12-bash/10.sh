#!/usr/bin/env bash
read -r n
for ((i=1;i<=n;i++)); do
    printf '%*s' "$((n-i))" ''
    for ((j=0;j<2*i-1;j++)); do printf '*'; done
    echo
done
