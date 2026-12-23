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

## Secure Boot certificate finding (route (d) VM proof, 2026-12-23)

The proof VM (kernel-default 7.3.10) installed the published
Emulators:Waydroid build `minder-kmp-default-261214.c1fcb08_k7.3.10_1-6.8`
and the module loaded and worked with Secure Boot off. Facts for
the Secure Boot story:

- `modinfo -F signer` on the shipped minder.ko says
  **"Emulators OBS Project"** — the module is signed with that
  project's OBS certificate (after the branch, rebuilds here will
  carry the home:Boo15mario:AccessOS project certificate instead).
- The KMP ships **no certificate file**: neither the base nor the
  flavor package contains anything under /etc/uefi/certs, and
  installing it did not add the project cert there (the directory
  held only openSUSE's own Secure Boot CA and signkey certs).
  So a Secure Boot user cannot enroll the key from the package
  alone today; the certificate has to come from the OBS project
  (build.opensuse.org project signing certificate) until this
  package grows one. Closing that gap — ship the project cert in
  the branched package or in the Access OS repo with the exact
  file name the user doc points at — is a named follow-up for
  the branch/upload pass. The user doc (access-os repo,
  opensuse/WAYDROID.md) states this plainly rather than
  pretending the file is in /etc/uefi/certs.

## Proof result (2026-12-23)

Full stack proven end to end on a KVM Tumbleweed install
(kernel-default 7.3.10-1.1): minder autoloaded at boot via the
package's modules-load.d entry, /dev/binder symlink and
/dev/minder present, `waydroid init` completed (Lineage 20
VANILLA images), waydroid-container active, a user session
reached Session RUNNING / Container RUNNING with
`sys.boot_completed=1`, and the Android home screen rendered in
a GNOME window (screendump evidence in ~/waydroid-proof on
hermes-boo). One packaging defect was found and fixed along the
way — in Alek's own waydroid package, not the KMP: see
waydroid/waydroid.spec 1.6.3-4 in this repo (python3.14 shebang).
