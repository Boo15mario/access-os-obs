Name:           piper-voice-en-us
Version:        1.0
Release:        2
Summary:        en_US Ryan (high) voice model for the Piper TTS engine

# Licensing, stated exactly as upstream states it:
# - The rhasspy/piper-voices repository (Hugging Face model card data for
#   rhasspy/piper-voices) declares "license: mit" for the voice models.
# - The MODEL_CARD shipped with THIS voice (en_US-ryan-high) states its
#   training dataset is RyanSpeech
#   (https://www.kaggle.com/datasets/roholazandie/ryanspeech) with
#   "License: CC BY-NC-SA 4.0".
# Both are recorded here; the dataset licence is the more restrictive
# statement and is therefore included in the License field.
License:        MIT AND CC-BY-NC-SA-4.0
URL:            https://huggingface.co/rhasspy/piper-voices
Source0:        en_US-ryan-high.onnx
Source1:        en_US-ryan-high.onnx.json
Source2:        MODEL_CARD-ryan-high

BuildArch:      noarch
# The engine that consumes these files. On openSUSE Tumbleweed the
# engine is Access OS's own OBS package "piper-tts" (the name the
# KIWI image uses); Fedora ships it as python3-piper-tts instead.
Requires:       piper-tts

# The .onnx model is a ~121 MB data blob; there is nothing to debug.
%global debug_package %{nil}

%description
The en_US Ryan (high quality, 22,050 Hz, single speaker) neural voice
model for Piper, a fast and local neural text-to-speech engine.

The model pair is installed to /usr/share/piper/voices/:
  en_US-ryan-high.onnx       (120,786,792 bytes)
  en_US-ryan-high.onnx.json  (phoneme map / inference config; piper
                              finds it automatically next to the .onnx)

Use it with, for example:
  piper --model /usr/share/piper/voices/en_US-ryan-high.onnx \
        -f out.wav -- 'Hello, world.'

Voice choice: en_US-ryan-high was preferred for Access OS; its .onnx
is 120,786,792 bytes (<= the ~130 MB ceiling set for this package),
so the fallback en_US-lessac-medium (63,201,294 bytes) was not used.

This package is built for Access OS, based on openSUSE. It is not
provided or supported by the openSUSE project.

%prep
# Sources are raw data files; nothing to unpack.

%build
# Nothing to build.

%install
install -d %{buildroot}%{_datadir}/piper/voices
install -p -m 0644 %{SOURCE0} %{buildroot}%{_datadir}/piper/voices/en_US-ryan-high.onnx
install -p -m 0644 %{SOURCE1} %{buildroot}%{_datadir}/piper/voices/en_US-ryan-high.onnx.json
install -d %{buildroot}%{_docdir}/%{name}
install -p -m 0644 %{SOURCE2} %{buildroot}%{_docdir}/%{name}/MODEL_CARD

%files
%dir %{_datadir}/piper
%dir %{_datadir}/piper/voices
%{_datadir}/piper/voices/en_US-ryan-high.onnx
%{_datadir}/piper/voices/en_US-ryan-high.onnx.json
%dir %{_docdir}/%{name}
%doc %{_docdir}/%{name}/MODEL_CARD

%changelog
* Tue Dec 22 2026 Alek Don Balaberda <alek@boo15mario.com> - 1.0-2
- Own /usr/share/piper, /usr/share/piper/voices and the
  package doc directory (%dir entries in %files). Pre-emptive
  fix from the OBS audit of the sibling packages: the OBS
  post-build filelist check fails builds with "directories
  not owned by a package" for exactly this shape (it failed
  access-os-arcade-config and access-os-plymouth-theme on
  their first OBS builds). Payload unchanged.

* Tue Dec 22 2026 Alek Don Balaberda <alek@boo15mario.com> - 1.0-1
- Adapt the Fedora/COPR spec for openSUSE Tumbleweed (OBS): drop
  %%{?dist} from Release; Requires repointed from Fedora's
  python3-piper-tts to the OBS package name piper-tts; "Fedora
  Remix" wording replaced with the "Based on openSUSE" form.
  Payload unchanged. This package can only install once piper-tts
  itself builds in the project.

* Sat Dec 12 2026 Alek Don Balaberda <alek@boo15mario.com> - 1.0-1
- Initial package of the en_US-ryan-high Piper voice for the Access OS
  COPR. Model files taken verbatim from rhasspy/piper-voices
  (en/en_US/ryan/high). sha256(onnx):
  b3990d7606e183ec8dbfba70a4607074f162de1a0c412e0180d1ff60bb154eca
