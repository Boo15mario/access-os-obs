# piper-voice-en-us-john-medium — OBS packaging for Access OS

Packaging record for the `piper-voice-en-us-john-medium` RPM (OBS project home:Boo15mario:AccessOS).

- Package: **piper-voice-en-us-john-medium 1.0-1** (noarch), LicenseRef-PublicDomain
  (voice model per its own MODEL_CARD from rhasspy/piper-voices;
  see the spec for the exact upstream licensing statements)
- What it is: the en_US-john-medium voice model for Piper, installed to
  /usr/share/piper/voices/. One of the license-clear voices selected
  for Access OS on 2026-12-28 (license audit:
  piper-voice-license-audit-2026-12-28); en_US-ljspeech-medium is
  the image default voice.

## Sources

The spec, the .onnx.json sidecar and the MODEL_CARD live in
this folder. The .onnx model itself is not committed to git (large
binary; recorded by sha256). At upload time, fetch it from
https://huggingface.co/rhasspy/piper-voices (en/en_US/john/medium) and verify
the sha256 below first.

| Source | sha256 |
|---|---|
| en_US-john-medium.onnx | 789c6c875726e627ddee93d51d8727859abe9c091c3d141591f4b83c2072e988 |
