# Build and publication status

Snapshot: ca81ee54b4737e2980b9e3a72fbac009a71bd1a2.
OBS lnvda revision 4; srcmd5 515512fbb1c9339cb360b87f70de804c.
Remote spec read back byte-identical; all four remote source MD5s matched.

Native build proof: fresh official Tumbleweed Cloud Snapshot20261228 guest,
2 CPUs, 2560 MiB, all BuildRequires from published system/AccessOS repos.
Exact committed spec: rpmbuild -ba exit 0, first attempt. %check CLI and
CLDR/docs resource checks passed. Native RPM Release is 0, not an OBS
scheduler release. Installed native main/keyd RPMs in the isolated guest;
unprivileged linda --help and --session-report exited 0, rpm -V found no
differences, keyd service stayed disabled. Payload verified main launcher,
keyd executable, Plasma Login Manager units/drop-in and LightDM templates.
No graphical/speech/keyboard capture integration claim is made.

Extra post-build Meson suites could not run: rpm removed the build tree.
The Fedora build independently ran portable/packaging suites (2 OK,
0 failures) in a clean Fedora45 mock build, exit 0. Native rpmbuild is not
claimed to be an OBS scheduler build or an rpmlint-clean result.

OBS scheduler remains blocked on linda-python and Factory WebKitGTK 4.1
packages at 2.54.6-1.1. linda-python rev2 is unchanged and blocked;
mathcat-for-c rev3 is unchanged and succeeded. The seven reported blocked
WebKit dependencies are webkitgtk3-devel, typelib-1_0-JavaScriptCore-4_1,
typelib-1_0-WebKit2-4_1, typelib-1_0-WebKit2WebExtension-4_1,
libjavascriptcoregtk-4_1-0, libwebkit2gtk-4_1-0 and
webkit2gtk-4_1-injected-bundles. They now exist in Factory's inventory and
webkitgtk:gtk3 reports succeeded; AccessOS readiness still has not caught
up. No forced rebuild, feature disabling or unrelated package changes.

Public repository was re-downloaded: old main/keyd snapshot
2026.3.1+git20261223022650.b2a1749ce8-3.1 still served. Old RPMs verified
against metadata SHA512 and queried for actual version/payload.
No new snapshot publication is claimed.

Final status checkpoint, 2026-12-30 20:26 UTC: the Factory WebKit stall
cleared naturally. AccessOS state is now building; linda-python rev2 is
building on i01-ch2b:3, lnvda rev4 is blocked ONLY on linda-python, and
mathcat-for-c rev3 succeeded. The snapshot itself did not change WebKit
requirements. Native build/install proof passed, but the OBS scheduler
build and public release remain pending. The buildinfo targets new version
2026.3.1+git20261229062010.ca81ee54b4-1.1. Final public metadata still serves
the Dec23 main/keyd; both old RPMs were re-downloaded and SHA512 verified.
See evidence/obs-final.xml and public-final-verification.json.

Check scheduler:

    osc api '/build/home:Boo15mario:AccessOS/_result?package=lnvda&package=linda-python&package=mathcat-for-c&view=status'

Check eventual build:

    osc buildlog home:Boo15mario:AccessOS lnvda openSUSE_Tumbleweed x86_64

Sources and compact build/readback/publication evidence are alongside this
file. Full local task report: /home/hermes/sarah-lnvda-upstream-pull-report.md.
