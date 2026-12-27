# hypridle 0.1.8 — Access OS Tumbleweed

Target: home:Boo15mario:AccessOS/openSUSE_Tumbleweed/x86_64.

Independently copied from openSUSE:Factory/hypridle revision 5, immutable
source identity `2cde3c75f9353511315fb03108e65922`. Native SUSE recipe,
licenses, config example and historical changelog are preserved, except
for fixing inherited example staging: stage in the build tree for RPM's
%doc copy instead of preinstalling into buildroot. Other source changes
are an Access OS changelog entry and pinning the inherited manual SCM
service to `v0.1.8`.

Access OS revision 3, source identity `6a0c06707c29e48538e7144c926e5bb0`:
https://api.opensuse.org/source/home:Boo15mario:AccessOS/hypridle?rev=6a0c06707c29e48538e7144c926e5bb0

The small `.obscpio` is committed byte-for-byte. Buildtime tar/recompress
services generate Source0 without fetching upstream. Do not regenerate
pinned archives from a moving SCM reference. SOURCE-RECORD.json records
Factory and current input MD5/SHA256; all current inputs were read back
from the immutable OBS revision and compared byte-for-byte locally.

BuildRequires use the existing project Hyprland closure and Factory base;
no additional repository paths are needed. Per-package metadata enables
debuginfo for this target before the final source commit. No services are
automatically enabled, no host installation or config-wm/image/Fedora/
MiracleWM changes were made. Build/publication is separate from runtime,
idle-inhibit, lock/unlock and accessibility acceptance testing.

PUBLICATION.json records the downloaded public binary, checksum, RPM header
version/DISTURL, and build/lint results after publication verification.

Final rpmlint: 0 errors, 1 warning (`no-%check-section`); no added filters.
Buildroot setup has a nonfatal Factory polkit-default-privs %post diagnostic:
missing `/etc/polkit-1/rules.d/90-default-privs.rules.new` (exit 2).
Package compilation and OBS install/remove checks passed. Upstream CMake
also reports deprecated make_directory and unused generic macro variables.
These are reported, not hidden or patched outside hypridle's scope.
