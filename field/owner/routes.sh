#!/bin/sh
set -euC
cd "$(dirname "$0")"
ssh -o BatchMode=yes -o StrictHostKeyChecking=yes -o ConnectTimeout=10 seo2 'python3 -B -' < routes.py > "seo2-routes-$(date -u +%Y%m%dT%H%M%SZ).json"
