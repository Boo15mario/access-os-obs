#!/bin/bash
# Reproduce Source0 and Source2, without Nix or network access during RPM build.
set -euo pipefail
if [ "$#" != 2 ]; then
    printf 'Usage: %s CLEAN_UPSTREAM_CHECKOUT DOCS_PYTHON\n' "$0" >&2
    exit 2
fi
upstream=$(realpath "$1")
python=$2
[ -x "$python" ] || { printf 'DOCS_PYTHON must be an executable path\n' >&2; exit 2; }
output=$(pwd)
commit=ca81ee54b4737e2980b9e3a72fbac009a71bd1a2
[ "$(git -C "$upstream" rev-parse HEAD)" = "$commit" ]
[ -z "$(git -C "$upstream" status --porcelain)" ]
work=$(mktemp -d "${TMPDIR:-$HOME/.hermes/cache/scratch}/lnvda-docs.XXXXXXXX")
trap 'rm -rf "$work"' EXIT
"$python" "$upstream/tools/build-artifacts" --docs-out "$work/user_docs-built" --doc-languages all
git -C "$upstream" archive --format=tar --prefix=lnvda-ca81ee54b4/ "$commit" | gzip -n > "$output/lnvda-ca81ee54b4.tar.gz"
tar --sort=name --owner=0 --group=0 --mtime=@0 --zstd -cf "$output/user-docs.tar.zst" -C "$work" user_docs-built
# Upstream's native engine is now C++; only the unchanged mathcat-for-c
# companion uses a Cargo vendor archive. No main vendor.tar.zst is needed.
sha256sum lnvda-ca81ee54b4.tar.gz user-docs.tar.zst
