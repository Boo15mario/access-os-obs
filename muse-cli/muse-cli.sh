#!/bin/sh
# muse-cli launcher.
#
# The application and its Python dependencies are bundled privately
# under /usr/lib/muse-cli (installed from the upstream wheels at
# package build time; see muse-cli.spec). Run them with the system
# Python 3, keeping the bundled tree first on PYTHONPATH.
PYTHONPATH="/usr/lib/muse-cli${PYTHONPATH:+:$PYTHONPATH}"
export PYTHONPATH
exec /usr/bin/python3 -m muse_cli "$@"
