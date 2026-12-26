# linux-tts for Access OS / OBS

Optional private CPU-only sd_audiocpp/Kokoro stack; Piper remains default.
See README.SUSE for dependencies, licenses and deliberately limited scope.

Upstream v0.1.3: 267ade1133de2a93dd077cbbd34d38a5fc196a65.
Source0 is git archive --prefix=linux-tts-0.1.3/ v0.1.3 | xz -T1
from https://github.com/gtubolcev/linux-tts.git .

The recipe and upstream archive are in this directory. Larger pinned dependency
archives are kept in OBS, not duplicated into git. Their immutable sources are:
https://api.opensuse.org/source/home:Boo15mario:AccessOS/linux-tts/audio-src.tar.xz?rev=5
https://api.opensuse.org/source/home:Boo15mario:AccessOS/linux-tts/espeak.tar.gz?rev=5
https://api.opensuse.org/source/home:Boo15mario:AccessOS/linux-tts/zyphra-src.tar.xz?rev=5
https://api.opensuse.org/source/home:Boo15mario:AccessOS/linux-tts/sonic-0.2.0.tar.gz?rev=5
Verify each using SOURCE-SHA256SUMS; dependency archive bytes unchanged from 0.1.2.

0.1.3 removes standalone engine targets/options that this recipe already disabled.
Remove -Dvosk/-Dkokoro/-Dteratts/-Dsherpa/-Dsilero, retaining -Daudiocpp=enabled,
-Dsonic=enabled and -Dtextnorm=enabled. Kokoro frontend/data still selected by
private eSpeak detection. All other flags, private paths, CPU model selection,
license installation and SUSE checks are unchanged. Apply the updated dependency
patch series carried in upstream's new archive, without enabling additional models.

OBS source revision 5, srcmd5 c41e8366753324f109863d9130980650.
Built successfully on openSUSE_Tumbleweed x86_64. Meson: 11 passed, 0 failed,
1 norm-rn skip for absent external RN_DATA; Zyphra C API test passed.
Actual rpmlint: 0 errors, 0 warnings (837 distro-default filtered findings;
no custom filter). Standard package installation/removal checks passed.

Published RPM downloaded from the public repository, not the build API:
https://download.opensuse.org/repositories/home:/Boo15mario:/AccessOS/openSUSE_Tumbleweed/x86_64/linux-tts-0.1.3-1.1.x86_64.rpm
SHA256: b731bc375671cd75054a6b8bcf260215314729338938d325a131cde6ccafc165
Version 0.1.3-1.1; DISTURL matches the revision-5 source hash above. Public
primary-metadata checksum verified. Old/new full RPM path inventories are
identical; private module/libraries/Kokoro data and CPU plugins retained;
configuration still pins the private Kokoro data directory and CPU backend.
No speechd.conf is shipped or default changed. Companion Kokoro model metadata
is unchanged. This bump does not claim fresh synthesis/session/Vulkan testing.
