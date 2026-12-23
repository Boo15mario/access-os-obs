# minder-kmp — Binder driver KMP for Waydroid (route (d))

Staged 2026-12-23 by Kate, per Boo15mario's approval of Waydroid
route (d): Waydroid as an optional Access OS component whose Binder
driver is the prebuilt minder KMP, not a custom kernel and not a
user-built DKMS module. Full evidence:
`access-os/opensuse` staging tree, WAYDROID-REQUIREMENTS.md.

## What this is

A vendored copy of the `minder-kmp` package from the OBS devel
project **Emulators:Waydroid** (maintainer jimed-rand), taken from
the public source listing on 2026-12-23:

- Source revision: rev 8, srcmd5 `58eff1f9657299fb13c466bcf4590e53`
- Files and their OBS-listed MD5s (all verified after download):
  - `_service` — `861af8883198dd2de1dce585d9bf72cb`
    (tar_scm on https://github.com/jimedranddotorg/minder.git, main)
  - `minder-kmp.spec` — `48bd8b2c2f98d1f732f640f4a1bb63f3`
  - `minder-kmp-preamble` — `7051d4d703d5559b5efcef47d10efe73`
  - `minder-kmp.rpmlintrc` — `96433ea94f02b72451ef833195a4ec38`
  - `minder-kmp.changes` — `2d62727b56c6fa52ebd0104a34dcc35f`

minder is a clean-room C++17 Binder IPC driver (GPL-2.0-only). The
KMP registers a `binder_linux` module alias and provides the
binder/hwbinder/vndbinder nodes Waydroid 1.6.3 requires. The base
package pulls the flavor subpackage matching the installed kernel
(`minder-kmp-default` / `minder-kmp-longterm`).

## State: NOT yet on OBS — one upload step remains

These sources are staged in this git repo (the packaging sources of
record) so the exact package can be branched/uploaded into
`home:Boo15mario:AccessOS` the moment an authenticated OBS route
exists. As of 2026-12-23 there is none from the build VM:

- osc 1.28.0 is configured for SSH-signature auth
  (`~/.config/osc/oscrc`, user Boo15mario, key
  `~/.ssh/obs_osc_ed25519.pub`), but the API returns **401** —
  the public key is not yet registered in Boo15mario's SUSEID
  account (Boo15mario's step: id.suse.com → settings →
  credentials → add SSH public key). After registration,
  `osc -A https://api.opensuse.org api /person/Boo15mario`
  must return 200; then either of these finishes the job:
  - `osc branch Emulators:Waydroid minder-kmp home:Boo15mario:AccessOS`
    (a _link branch — OBS rebuilds it on the same
    openSUSE:Factory/snapshot path Emulators:Waydroid uses), or
  - upload this directory's sources as the package content.
- The earlier OBS rounds (Dec 21–22) uploaded through the
  signed-in browser session instead; that route also works for
  this package.

Until that step lands, Waydroid's opt-in install (see
`access-os` repo, `opensuse/WAYDROID.md`) takes `waydroid` and its
gbinder stack from home:Boo15mario:AccessOS (already published:
waydroid 1.6.3-3.1, libgbinder1, libglibutil1, python3-gbinder)
and `minder-kmp` from the Emulators:Waydroid repository.

## Kernel/KMP pairing (the lag risk, stated plainly)

OBS rebuilds this KMP against the current Factory kernel, but a
rebuild can lag a kernel bump by days (observed 2026-12-23:
Emulators:Waydroid's minder-kmp-default was built for k7.3.9
while kernel-default 7.3.10 was already shipping; the longterm
build was current at k6.18.68). Mitigations already in place by
design: Tumbleweed's multiversion kernel keeps the previous
kernel (and its matching KMP) installed and bootable, so a lag
window degrades Waydroid to "boot the previous kernel" rather
than breaking the system. The user doc (WAYDROID.md) says this
in plain language. No kernel pinning is applied to the Desktop
image — pinning the kernel for an optional component would hold
back security updates for every user, including those who never
enable Waydroid.
