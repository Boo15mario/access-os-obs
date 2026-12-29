# piper-tts — OBS packaging for Access OS

Piper 1.9.3 for home:Boo15mario:AccessOS/openSUSE_Tumbleweed, x86_64.
Authored as Boo15mario. OBS revision 7, source MD5
90c0f20078ee9b01ef8a7404a2c24694.

## Adaptation

The upstream module/data now lives under src/piper_tts. Both /usr/bin/piper
and /usr/bin/piper-tts are installed, together with the deprecated piper
compatibility Python module. Python 3.14 and the existing mandatory runtime
dependency set remain unchanged.

The refreshed CMake patch uses pkg-config's imported system espeak-ng target
instead of downloading/building a private static library. It locates either
/usr/share/espeak-ng-data or openSUSE's versioned directory. The spec stages
the same data before setup.py enumerates package_data.

Upstream's private espeak source-patching machinery is removed together with
ExternalProject: its Kyrgyz/Uzbek/Assamese/Odia/Bengali dictionary changes
are not applied to system espeak/data, and Windows-only private-library
patches do not apply. This deliberately retains the previous distro-system
espeak policy; it is not a claim of parity with upstream's private dictionary
fixes. No system espeak package is changed.

The complete GitHub API archive has top-level directory
OHF-Voice-piper1-gpl-1b1c60c, used literally in %setup.
Source archive SHA256:
ad463b08f44903a009fee3a1ab8e96cdc4beabbd99720a15a8ec9684c132b9f4

## Verified publication

OBS build succeeded; all committed source bytes were read back at revision 7.
Public repository RPM downloaded and repository metadata/RPM checksums verified:
https://download.opensuse.org/repositories/home:/Boo15mario:/AccessOS/openSUSE_Tumbleweed/x86_64/piper-tts-1.9.3-1.1.x86_64.rpm

RPM header is 1.9.3-1.1 and DISTURL identifies the revision 7 source MD5.
Payload confirms both console commands, piper_tts/espeakbridge.so and
piper_tts/espeak-ng-data/en_dict. ELF DT_NEEDED confirms libespeak-ng.so.1.

The build is not lint-clean: rpmlint reports 49 errors, 14 warnings,
13 filtered (98 badness), including bytecode/source mtime inconsistencies,
training-module shebangs, shipped espeakbridge.c, duplicate entry points and
macro/no-check warnings. OBS accepts the build. No checks suppressed or
unrelated packaging cleanup included in this adaptation.

## Capture-level runtime proof

Executed the published RPM's piper-tts script/modules/bridge/data in a
disposable Python 3.14.9 venv inside bubblewrap on hermes-boo (read-only host
root, isolated network/PID/IPC/UTS). Used venv ONNX Runtime 1.32.0 and Debian's
system libespeak-ng.so.1; this is not a full installed Tumbleweed test.

Voice came from the public Access OS
piper-voice-en-us-joe-medium-1.0-1.1.noarch.rpm. Its config declares Piper
1.5.0 and vowel clusters. Synthesis exited 0 and produced mono 22050-Hz
PCM16 WAV: 10.4489795918 seconds, normalized RMS 0.0943858747
(-20.50186 dBFS), peak 0.9999694824 (-0.000265 dBFS). Capture-level only,
not ear-verified or transcribed. No permanent host installation.

## Fedora ownership

Piper engine is Fedora-base only, not Boo15mario COPR packaging. Both current
access-copr branches, the COPR project package inventory and published
Fedora 43/44/45 metadata were inspected. They contain voice packages but no
standalone engine recipe/build. Fedora 45 supplies python3-piper-tts from
python-piper-tts. No access-copr changes or COPR submission were needed.
