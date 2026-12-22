# piper-voice-en-us — OBS packaging for Access OS

Packaging record for the `piper-voice-en-us` RPM in the OBS project
[home:Boo15mario:AccessOS](https://build.opensuse.org/package/show/home:Boo15mario:AccessOS/piper-voice-en-us),
built for `openSUSE_Tumbleweed` (package is noarch).

- Package: **piper-voice-en-us 1.0-1** (noarch), MIT AND CC-BY-NC-SA-4.0
  (voice model MIT per rhasspy/piper-voices; the RyanSpeech training
  dataset is CC BY-NC-SA 4.0 — both stated in the spec)
- OBS build: **not yet submitted** — staged 2026-12-22, upload-ready.
  No authenticated OBS route was available to the staging session
  (osc has no credentials configured; the Dec 21 branding upload
  went through Alek's signed-in web UI). Upload via the signed-in
  browser or an authenticated `osc commit` of this directory.
- What it is: the en_US Ryan (high) voice model for Piper, installed
  to /usr/share/piper/voices/. Without it the image's Piper wiring
  in config.sh stays inert and Orca falls back to espeak-ng.
- Local validation: the adapted spec was built end-to-end with
  rpmbuild on 2026-12-22 (with the real .onnx in place) and produced
  a clean noarch RPM.
- Dependency note: `Requires: piper-tts` — this package can only
  install once the piper-tts engine package builds in the project.
  Its `teams/desktop.xml` entry is uncommented together with
  piper-tts's.

## Adaptation from the Fedora/COPR spec (1.0-1)

- `Release: 1%{?dist}` → `1`.
- Requires repointed from Fedora's `python3-piper-tts` to the OBS
  package name `piper-tts`.
- "Fedora Remix" wording replaced with the "Based on openSUSE" form.
- Payload unchanged.

## Sources

The spec, the .onnx.json sidecar and the MODEL_CARD live in this
folder. The 116 MB .onnx model itself is not committed to git (the
access-copr convention: large binaries are recorded by sha256);
at upload time, copy it from `~/workspace/piper-packaging/` on the
build workstation and verify the sha256 below before committing
the package to OBS.

| Source | sha256 |
|---|---|
| piper-voice-en-us.spec | 07e96444dc7dd601286cef71ddb87c7fa4385143ef01c1d6750b013075d738d7 |
| en_US-ryan-high.onnx (in ~/workspace/piper-packaging/) | b3990d7606e183ec8dbfba70a4607074f162de1a0c412e0180d1ff60bb154eca |
| en_US-ryan-high.onnx.json | c6d3b98f08315cb4bebf0d49d50fc4ff491b503c64b940cd3d5ca28543b48011 |
| MODEL_CARD-ryan-high | 7c3b337dd4e96c3f311f476118b15d93867aefa4bee54263e250c45f759fad0d |
