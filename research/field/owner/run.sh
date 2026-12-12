#!/bin/sh
set -eu
cd "$(dirname "$0")"
set -C
ssh -o BatchMode=yes -o StrictHostKeyChecking=yes -o ConnectTimeout=10 seo3 'python3 -B -' < aggregate.py > "seo3-$(date -u +%Y%m%dT%H%M%SZ).json"
