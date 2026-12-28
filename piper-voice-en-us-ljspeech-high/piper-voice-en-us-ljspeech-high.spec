Name:           piper-voice-en-us-ljspeech-high
Version:        1.0
Release:        1
Summary:        en_US LJSpeech (high) voice model for the Piper TTS engine

# Licensing, stated exactly as upstream states it:
# The MODEL_CARD shipped with this voice states its training dataset
# is the LJSpeech dataset with "License: public domain".
License:        LicenseRef-PublicDomain
URL:            https://huggingface.co/rhasspy/piper-voices
Source0:        en_US-ljspeech-high.onnx
Source1:        en_US-ljspeech-high.onnx.json
Source2:        MODEL_CARD-ljspeech-high

BuildArch:      noarch
# The engine that consumes these files. On openSUSE Tumbleweed the
# engine is Access OS's own OBS package "piper-tts" (the name the
# KIWI image uses); Fedora ships it as python3-piper-tts instead.
Requires:       piper-tts

# The .onnx model is a large data blob; there is nothing to debug.
%global debug_package %{nil}

%description
The en_US LJSpeech (high quality, 22,050 Hz, 1
speaker(s)) neural voice model for Piper, a fast and local neural
text-to-speech engine.

The model pair is installed to /usr/share/piper/voices/:
  en_US-ljspeech-high.onnx       (114,199,011 bytes)
  en_US-ljspeech-high.onnx.json  (phoneme map / inference config; piper
                              finds it automatically next to the .onnx)

Use it with, for example:
  piper --model /usr/share/piper/voices/en_US-ljspeech-high.onnx \
        -f out.wav -- 'Hello, world.'

This package is built for Access OS, based on openSUSE. It is not
provided or supported by the openSUSE project.

%prep
# Sources are raw data files; nothing to unpack.

%build
# Nothing to build.

%install
install -d %{buildroot}%{_datadir}/piper/voices
install -p -m 0644 %{SOURCE0} %{buildroot}%{_datadir}/piper/voices/en_US-ljspeech-high.onnx
install -p -m 0644 %{SOURCE1} %{buildroot}%{_datadir}/piper/voices/en_US-ljspeech-high.onnx.json
install -d %{buildroot}%{_docdir}/%{name}
install -p -m 0644 %{SOURCE2} %{buildroot}%{_docdir}/%{name}/MODEL_CARD

%files
%dir %{_datadir}/piper
%dir %{_datadir}/piper/voices
%{_datadir}/piper/voices/en_US-ljspeech-high.onnx
%{_datadir}/piper/voices/en_US-ljspeech-high.onnx.json
%dir %{_docdir}/%{name}
%doc %{_docdir}/%{name}/MODEL_CARD

%changelog
* Mon Dec 28 2026 Alek Don Balaberda <alek@boo15mario.com> - 1.0-1
- Initial package of the en_US-ljspeech-high Piper voice for Access OS.
  Model files taken verbatim from rhasspy/piper-voices
  (en/en_US/ljspeech/high). sha256(onnx):
  5d4f08ba6a2a48c44592eed3ce56bf85e9de3dd4e20df90541ae68a8310c029a
