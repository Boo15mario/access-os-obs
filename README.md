# access-os-obs

OBS packaging sources for Access OS's Tumbleweed edition ("Based on
openSUSE") — the openSUSE Build Service counterpart of
[access-copr](https://github.com/Boo15mario/access-copr), which holds
the Fedora edition's COPR packaging the same way: one directory per
package, with the spec, its sources, and a README recording the
build.

These sources feed the OBS project
[home:Boo15mario:AccessOS](https://build.opensuse.org/project/show/home:Boo15mario:AccessOS)
(one repository, openSUSE_Tumbleweed, x86_64, against
openSUSE:Factory/standard). Published builds land at
https://download.opensuse.org/repositories/home:/Boo15mario:/AccessOS/openSUSE_Tumbleweed/
and the Access OS KIWI tree consumes that repository in its Desktop
image.

Project-level files at the root of this repo:

- `PLAN.md` — the OBS setup plan: project design, package priority
  order, and how the KIWI tree consumes the project.
- `project-meta.xml` — the project definition (title, description,
  maintainer, repository) as uploaded to OBS.
- `project-config` — the project config (prjconf), deliberately
  near-empty; entries are added only when a build proves one is
  needed.

## Packages

- **access-os-branding** — Access OS's identity package and its
  distribution-release replacement: owns os-release, ships
  AccessOS.prod, its own zypp vendors.d, console/motd banners, and
  the wallpaper set. Version 1.1 is built and published in the OBS
  project. See `access-os-branding/README.md`.

The remaining seven own packages were staged on 2026-12-22 (specs
adapted from their Fedora/COPR counterparts, every dependency name
verified against Tumbleweed oss metadata) and are **upload-ready
but not yet submitted** — the staging session had no authenticated
OBS route (osc carries no credentials; the branding upload went
through the signed-in web UI). Each package's README records its
adaptation, its local validation, and its source checksums; large
payloads are recorded by sha256 there rather than committed, per
the access-copr convention. In `PLAN.md` priority order:

- **access-os-plymouth-theme** — the boot theme; complete sources
  in its folder. See `access-os-plymouth-theme/README.md`.
- **piper-voice-en-us** — the en_US Ryan (high) Piper voice;
  Requires the piper-tts package below. See
  `piper-voice-en-us/README.md`.
- **piper-tts** — the Piper engine (1.4.2), ported from Fedora's
  python-piper-tts; complete sources including the
  system-espeak-ng CMake patch (authored, applies cleanly, not yet
  build-tested). See `piper-tts/README.md`.
- **blindpilot** — upstream's PyInstaller bundle in a private
  directory, with the bogus-Provides fix carried over. See
  `blindpilot/README.md`.
- **muse-cli** — vendored PyPI wheels, retargeted to Tumbleweed's
  Python 3.14 (cp314 cffi wheel). See `muse-cli/README.md`.
- **codex-cli** — vendored npm tarballs; `Requires: nodejs`
  verified resolvable on Tumbleweed. See `codex-cli/README.md`.
- **access-os-arcade-config** — inert ES-DE templates for the
  Arcade profile (a later stage; nothing in the Desktop image
  waits on it). See `access-os-arcade-config/README.md`.

Later phases, not yet present: waydroid and the System76 package
set.
