# access-os-arcade-config — OBS packaging for Access OS

Packaging record for the `access-os-arcade-config` RPM in the OBS
project
[home:Boo15mario:AccessOS](https://build.opensuse.org/package/show/home:Boo15mario:AccessOS/access-os-arcade-config),
built for `openSUSE_Tumbleweed` (package is noarch).

- Package: **access-os-arcade-config 1.0-2** (noarch), CC0-1.0
- OBS build: **not yet submitted** — staged 2026-12-22, upload-ready.
  No authenticated OBS route was available to the staging session
  (osc has no credentials configured; the Dec 21 branding upload
  went through Alek's signed-in web UI). Upload via the signed-in
  browser or an authenticated `osc commit` of this directory.
- What it is: the inert EmulationStation-DE templates for the
  Access OS Arcade profile (autostart entry, seeded settings,
  custom systems), installed under /usr/share/access-os/arcade/
  and copied into place by the installer's profile step only when
  the Arcade profile is chosen. Deliberately no Requires on
  emulationstation-de — Desktop installs must stay clean.
- Priority note: this is the last of the eight own packages for a
  reason — the Arcade profile is a later stage of the Tumbleweed
  edition, emulationstation-de is in Tumbleweed oss proper, and
  nothing in the Desktop image waits on this package (it has no
  entry in `teams/desktop.xml`).
- Local validation: the adapted spec was built end-to-end with
  rpmbuild on 2026-12-22 and produced a clean noarch RPM; the
  spec also parses clean (`rpmspec -P`).

## Adaptation from the Fedora/COPR spec (1.0-2)

- `Release: 2%{?dist}` → `2`; "Fedora Remix" wording replaced with
  the "Based on openSUSE" form (Summary and %description).
- Payload and the no-Requires design unchanged.

## Sources

Complete in this folder: the spec and the three template files.

| Source | sha256 |
|---|---|
| access-os-arcade-config.spec | f4ff35caa2ddc346f38b1b7626fd4a718162ae75d239108ec1862dcaa210f1f8 |
| es-de-autostart.desktop | 82420c9cf04aac1dfa2d79cebeb519bad6b8f2fc1a8350e11750b8a5179ef2b7 |
| es_settings.xml | 24f3c41186aef93f74631767067fc5d95c54be87950a5abff2c82ae3c17e172a |
| es_systems.xml | b1b9439494a9f6c5530ee858a4463c888388b0696b5834a1f5a6bdb6995fb3c4 |
