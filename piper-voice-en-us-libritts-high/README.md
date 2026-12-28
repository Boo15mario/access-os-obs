# piper-voice-en-us-libritts-high — OBS packaging for Access OS

Packaging record for the `piper-voice-en-us-libritts-high` RPM (OBS project home:Boo15mario:AccessOS).

- Package: **piper-voice-en-us-libritts-high 1.0-1** (noarch), CC-BY-4.0
  (voice model per its own MODEL_CARD from rhasspy/piper-voices;
  see the spec for the exact upstream licensing statements)
- What it is: the en_US-libritts-high voice model for Piper, installed to
  /usr/share/piper/voices/. One of the license-clear voices selected
  for Access OS on 2026-12-28 (license audit:
  piper-voice-license-audit-2026-12-28); en_US-ljspeech-medium is
  the image default voice.

## Sources

The spec, the .onnx.json sidecar, the license text and the MODEL_CARD live in
this folder. The .onnx model itself is not committed to git (large
binary; recorded by sha256). At upload time, fetch it from
https://huggingface.co/rhasspy/piper-voices (en/en_US/libritts/high) and verify
the sha256 below first.

| Source | sha256 |
|---|---|
| en_US-libritts-high.onnx | 9127a559e11603f10b366d1a20ac7426826081dbc521de4c2420c57728d73f0f |
