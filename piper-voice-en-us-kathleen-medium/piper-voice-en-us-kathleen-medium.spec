Name:           piper-voice-en-us-kathleen-medium
Version:        1.0
Release:        1
Summary:        en_US Kathleen (medium) voice model for the Piper TTS engine

# Licensing, stated exactly as upstream states it:
# The MODEL_CARD shipped with this voice states its training dataset
# is CC0; the voice was fine-tuned from hifi_tts_92, which is
# CC BY 4.0, so attribution to the Hi-Fi TTS dataset is required.
# The CC BY 4.0 text is included in this package's documentation,
# and the MODEL_CARD carries the dataset attribution. (Note: the
# separate kathleen-low voice is NOT packaged here; its card states
# it was fine-tuned from the Ryan voice, CC BY-NC-SA 4.0 lineage.)
License:        CC0-1.0 AND CC-BY-4.0
URL:            https://huggingface.co/rhasspy/piper-voices
Source0:        en_US-kathleen-medium.onnx
Source1:        en_US-kathleen-medium.onnx.json
Source2:        MODEL_CARD-kathleen-medium
Source3:        LICENSE-CC-BY-4.0.txt

BuildArch:      noarch
# The engine that consumes these files. On openSUSE Tumbleweed the
# engine is Access OS's own OBS package "piper-tts" (the name the
# KIWI image uses); Fedora ships it as python3-piper-tts instead.
Requires:       piper-tts

# The .onnx model is a large data blob; there is nothing to debug.
%global debug_package %{nil}

%description
The en_US Kathleen (medium quality, 22,050 Hz, 1
speaker(s)) neural voice model for Piper, a fast and local neural
text-to-speech engine.

The model pair is installed to /usr/share/piper/voices/:
  en_US-kathleen-medium.onnx       (63,221,984 bytes)
  en_US-kathleen-medium.onnx.json  (phoneme map / inference config; piper
                              finds it automatically next to the .onnx)

Use it with, for example:
  piper --model /usr/share/piper/voices/en_US-kathleen-medium.onnx \
        -f out.wav -- 'Hello, world.'

This package is built for Access OS, based on openSUSE. It is not
provided or supported by the openSUSE project.

%prep
# Sources are raw data files; nothing to unpack.

%build
# Nothing to build.

%install
install -d %{buildroot}%{_datadir}/piper/voices
install -p -m 0644 %{SOURCE0} %{buildroot}%{_datadir}/piper/voices/en_US-kathleen-medium.onnx
install -p -m 0644 %{SOURCE1} %{buildroot}%{_datadir}/piper/voices/en_US-kathleen-medium.onnx.json
install -d %{buildroot}%{_docdir}/%{name}
install -p -m 0644 %{SOURCE2} %{buildroot}%{_docdir}/%{name}/MODEL_CARD
install -p -m 0644 %{SOURCE3} %{buildroot}%{_docdir}/%{name}/LICENSE-CC-BY-4.0.txt

%files
%dir %{_datadir}/piper
%dir %{_datadir}/piper/voices
%{_datadir}/piper/voices/en_US-kathleen-medium.onnx
%{_datadir}/piper/voices/en_US-kathleen-medium.onnx.json
%dir %{_docdir}/%{name}
%doc %{_docdir}/%{name}/MODEL_CARD
%doc %{_docdir}/%{name}/LICENSE-CC-BY-4.0.txt

%changelog
* Mon Dec 28 2026 Alek Don Balaberda <alek@boo15mario.com> - 1.0-1
- Initial package of the en_US-kathleen-medium Piper voice for Access OS.
  Model files taken verbatim from rhasspy/piper-voices
  (en/en_US/kathleen/medium). sha256(onnx):
  173115e17ff8efb7aa895a4957fb0bccf7c6d9048d82f8c5821902a68f959cc3
