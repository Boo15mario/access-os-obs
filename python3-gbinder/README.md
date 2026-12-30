# python3-gbinder — OBS packaging for Access OS

Recipe for [home:Boo15mario:AccessOS/python3-gbinder](https://build.opensuse.org/package/show/home:Boo15mario:AccessOS/python3-gbinder), openSUSE_Tumbleweed x86_64.

## 1.3.1 update

- Upstream tag `1.3.1` resolves to `86b8feba4cacd0952b010d1c3af6a29a0c146ced`.
- Pinned GitHub archive is renamed `gbinder-python-1.3.1.tar.gz`; SHA256 `9fb823fc7fd1af728cd4553c6a0c9fa91c347a7b6cdd42c6cf0a4f3bf04a107b`.
- Dropped `cython3-noexcept.patch`: all nine added callback declarations are present exactly upstream. All five reverse-patch hunks succeed with offsets/fuzz because surrounding source evolved. No patch hunk remains needed.
- Updated `%setup` for the full-commit archive root. Upstream now calls `cythonize()` unconditionally; its former `--cython` option is removed from the build command.
- Keeps the original Python 3.14 target and dependency chain: libglibutil -> libgbinder -> python3-gbinder -> Waydroid.
- Added a real installed-buildroot import/ServiceManager assertion in `%check`.
- Preserved the old packaging history in a valid SUSE `.changes` file.

OBS source revision 5, srcmd5 `6435c4aec82eaf583b65e66ecb314b5f`, builds `1.3.1-2.1`. Revision 4 was the initial update; revision 5 removes a macro-in-comment warning only. Import, install/remove and filelist checks passed. Final rpmlint: 0 errors, 1 inherited unstripped-binary warning, 8 filtered, 0 badness. No warning filter added or unrelated package changed.

Publication evidence is recorded separately in `PUBLICATION.json` and `evidence-1.3.1/`. **Public publication remains blocked** by the unrelated linda-python/lnvda chain awaiting Factory webkitgtk:gtk3. The previous 1.1.1-3.6 remains public; the new 1.3.1-2.1 URL is not yet available. Build success alone is not publication. No real Android binder/container runtime test is claimed.

## COPR scope

No python3-gbinder recipe or gbinder reference exists in any discovered access-copr remote branch (main, config-wm-release12-stage, miracle-wm-0.13-stage), nor package history. Conditional COPR recipe staging is not applicable. No COPR submission or credential discovery was attempted.
