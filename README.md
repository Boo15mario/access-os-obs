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

Planned, in the priority order from `PLAN.md` (not yet in this
repo): access-os-plymouth-theme, piper-voice-en-us, piper-tts,
blindpilot, muse-cli, codex-cli, access-os-arcade-config. Later
phases, also not present: waydroid and the System76 package set.
