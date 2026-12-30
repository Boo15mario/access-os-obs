# hypr-access-announcer — OBS packaging

OBS: `home:Boo15mario:AccessOS/hypr-access-announcer`, `openSUSE_Tumbleweed`,
x86_64. Source revision **5**, MD5 `8710d67f1ac5ed671d1261576f94a316`.
Published RPM: `hypr-access-announcer-0.1.0-5.1.x86_64.rpm` (OBS generates
the release number; the spec's Release field is not used literally).

## Source

Upstream: Boo15mario/hypr-access, tag `v0.1.0` =
`e571c3fb75f19dd430dd8f55cb5fb8ec343c92ba`. `hypr-access-announcer-0.1.0.tar.gz`
is `git archive` of that tag with prefix `hypr-access-announcer-0.1.0/`
(sha256 `b1f837625e78f922778dee4624a8455bc314b89d18c9479b67f05a6bc0a77ee7`).

The v0.1.0 tag was moved once before anything published (ba60ee0 ->
e571c3f): e571c3f makes the plugin's install destination follow
CMAKE_INSTALL_LIBDIR, without which it landed in /usr/lib instead of
/usr/lib64.

## Why this package exists

The plugin is a Hyprland 0.57.2 plugin; the loader verifies a hash
composed from the Hyprland headers it was built against, so it must be
built against the exact compositor it loads into. Building here,
against this project's own hyprland-devel (Hyprland 0.57.2), makes the
hash match the shipped compositor by construction.

The packaged route replaces hyprpm on Access OS images: the WM image
ships hyprpm but no git, compiler, CMake or headers (and its overlay
has no room to add them), so the documented `hyprpm add` route cannot
work there. Verified 2026-12-29 in a disposable guest: the plugin
loads into the packaged compositor, registers, announces, and unloads
cleanly.

## Build notes (three failed submissions before the success)

1. Rev 1 failed to link: the openSUSE cmake preset adds
   `-Wl,--no-undefined`, but a plugin must keep its compositor
   symbols undefined. The spec overrides CMAKE_SHARED_LINKER_FLAGS
   (its own -D comes last and wins). Note for future editors: never
   write a literal %-macro name in a spec comment — rpmbuild expands
   macros in comments and mangles the invocation (rev 2's failure).
2. Rev 3/4 linked but installed to /usr/lib (the upstream literal
   `lib/` destination) — fixed upstream by the libdir change above.
3. The post-build filelist check required the package to own
   `/usr/lib64/hypr-access` itself: `%dir` added.

The build also compiles the repo's test tools (loader harness and
header-hash probe, wired into CTest in e571c3f's parent commit); they
are not installed and do not run in the OBS build. They run green from
a clean clone (100% tests passed, 2/2).

## Verification

Publication proven from the public repository, not from build success:
`hypr-access-announcer-0.1.0-5.1.x86_64.rpm` downloaded from
download.opensuse.org (33,645 bytes, sha256
`dd4ce2d7a33ae8f2f28d4f94f04c59c13e0e90582e5a2a432b3d1578ee093f73`).
Payload: `/usr/lib64/hypr-access/hypr-access-announcer.so` (59,664
bytes, sha256
`695555fb96127c44800356dc924936b953f5792619ea28d08edb5a413da484c7`,
BuildID 43842b810f4067825c59aca543e5ccf92714a098 — the same BuildID the
build's debuginfo package provides), exporting pluginAPIVersion,
pluginInit and pluginExit; plus README.md as %doc and the LICENSE.
See PUBLICATION.json.
