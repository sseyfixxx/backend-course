#!/usr/bin/env bash
read -r n
sum=0
for ((i=1;i<=n;i++)); do ((sum+=i)); done
echo "$sum"
