# Recorded replay inputs

The two timestamped folders hold the exact public board response bytes and their original metadata from `artifacts/evidence/<folder>`. Parse as untrusted data only. Never serve, render or execute captured pages. The response headers are restricted to the collector allowlist. The competition file contains historical public search observations, used only for the matching snapshot.

The two JSON responses retain the original decision timestamp, provider, model selection, request and instruction hashes and structured answer. The source paths and SHA-256 digests identify the private originals. Account diagnostics, quota and usage events remain local. Each run verifies its board bytes and gateway fingerprints. The original metadata and recordings remain unchanged in local storage. New captures belong in ignored storage until reviewed individually.
