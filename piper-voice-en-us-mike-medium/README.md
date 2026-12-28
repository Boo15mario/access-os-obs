# piper-voice-en-us-mike-medium — OBS packaging for Access OS

Packaging record for the `piper-voice-en-us-mike-medium` RPM (OBS project home:Boo15mario:AccessOS).

- Package: **piper-voice-en-us-mike-medium 1.0-1** (noarch), CC0-1.0
  (voice model per its own MODEL_CARD from rhasspy/piper-voices;
  see the spec for the exact upstream licensing statements)
- What it is: the en_US-mike-medium voice model for Piper, installed to
  /usr/share/piper/voices/. One of the license-clear voices selected
  for Access OS on 2026-12-28 (license audit:
  piper-voice-license-audit-2026-12-28); en_US-ljspeech-medium is
  the image default voice.

## Sources

The spec, the .onnx.json sidecar, the license text and the MODEL_CARD live in
this folder. The .onnx model itself is not committed to git (large
binary; recorded by sha256). At upload time, fetch it from
https://huggingface.co/rhasspy/piper-voices (en/en_US/mike/medium) and verify
the sha256 below first.

| Source | sha256 |
|---|---|
| en_US-mike-medium.onnx | 6876866e3dfadc7f044bc5e4fbac16c47b5a1e79eaec04e3bb0c2c6e9da8a857 |
