# codex-cli — OBS packaging for Access OS

Packaging record for the `codex-cli` RPM in the OBS project
[home:Boo15mario:AccessOS](https://build.opensuse.org/package/show/home:Boo15mario:AccessOS/codex-cli),
built for `openSUSE_Tumbleweed` (x86_64 only — upstream ships no
other Linux build).

- Package: **codex-cli 0.179.0-1**, Apache-2.0
- OBS build: **not yet submitted** — staged 2026-12-22, upload-ready.
  No authenticated OBS route was available to the staging session
  (osc has no credentials configured; the Dec 21 branding upload
  went through Alek's signed-in web UI). Upload via the signed-in
  browser or an authenticated `osc commit` of this directory.
- What it is: OpenAI's Codex CLI, bundled from the upstream npm
  distribution (@openai/codex Node launcher +
  @openai/codex-linux-x64 native binary) into the private
  directory /usr/lib/codex-cli, with /usr/bin/codex as the
  launcher. No network at install time.

## Adaptation from the Fedora/COPR spec (0.179.0-1)

- `Release: 1%{?dist}` → `1`; "Fedora Remix" wording replaced with
  the "Based on openSUSE" form.
- `Requires: nodejs` carries over unchanged: verified against
  Tumbleweed oss metadata (2026-12-22) that the bare `nodejs` name
  is Provided by nodejs-default and nodejs26, so the requirement
  resolves even though openSUSE versions its Node packages.
- The private-directory Provides/Requires exclusions and the
  no-strip setting carry over unchanged.
- Local validation: the adapted spec was built end-to-end with
  rpmbuild on 2026-12-22 and produced a clean x86_64 RPM; the
  spec also parses clean (`rpmspec -P`).

## Sources

The spec and the launcher script live in this folder. The two npm
tarballs (155 MB together) are not committed to git (the
access-copr convention: large binaries are recorded by sha256);
at upload time, copy them from
`~/workspace/codex-cli-packaging/vendor/` on the build workstation
and verify the sha256 values below (they match the npm registry
digests recorded at Fedora packaging time) before committing the
package to OBS.

| Source | sha256 |
|---|---|
| codex-cli.spec | 7c955d5a2316f6ee02cd37956adbfe4a5463bc83e96946336f0bab97e3778e2d |
| codex.sh | 514fceb40f891ca12761321a5ba12b9cabefdbe7763614292aeced3438a0d69c |
| codex-0.179.0.tgz | 5d4c949982396e7cdab06646913bd7b45349021d533658bc35adb5c0ab638363 |
| codex-0.179.0-linux-x64.tgz | d30846a4ec4cf6176887936b204af7cf2125c06869958194856a4cc5d08e4810 |
