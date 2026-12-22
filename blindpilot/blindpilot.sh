#!/bin/sh
# blindpilot launcher.
#
# The application is upstream's official Linux build: a PyInstaller
# bundle installed privately under /usr/lib/blindpilot (its own
# Python 3.12, wxPython/wxWidgets 3.3 and GTK 3 ride along in the
# bundle's _internal directory; see blindpilot.spec). The bundled
# executable resolves _internal relative to its own path, so it can
# be exec'd in place from any working directory.
exec /usr/lib/blindpilot/BlindPilot "$@"
