#!/bin/sh
# codex-cli launcher.
#
# The upstream npm packages (@openai/codex plus the linux-x64 platform
# package with the native binary) are bundled privately under
# /usr/lib/codex-cli (installed from the upstream npm tarballs at
# package build time; see codex-cli.spec). This runs upstream's own
# Node entry point, which locates and execs the native binary.
exec /usr/bin/node /usr/lib/codex-cli/node_modules/@openai/codex/bin/codex.js "$@"
