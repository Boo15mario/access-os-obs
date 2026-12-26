# Private CPU-only sd_audiocpp stack. Dependency commits and changes are in README.SUSE.
%define priv %{_prefix}/lib/linux-tts
# Private SONAMEs must not satisfy distro dependencies (not an rpmlint filter).
%global __provides_exclude_from ^%{priv}/.*$
%global __requires_exclude ^lib(audiocpp|ggml[^()]*|espeak-ng|zyphra_textnorm|espeak-guard)\\.so.*$
Name:           linux-tts
Version:        0.1.3
Release:        0
Summary:        Opt-in resident audiocpp speech module
License:        GPL-3.0-or-later AND Apache-2.0 AND MIT AND BSD-2-Clause AND BSD-3-Clause AND Unicode-3.0
URL:            https://github.com/gtubolcev/linux-tts
Source0:        linux-tts-0.1.3.tar.xz
Source1:        audio-src.tar.xz
Source2:        espeak.tar.gz
Source3:        zyphra-src.tar.xz
Source4:        README.SUSE
Source5:        sonic-0.2.0.tar.gz
BuildRequires:  cmake
BuildRequires:  gcc-c++
BuildRequires:  meson
BuildRequires:  ninja
BuildRequires:  pkgconfig
BuildRequires:  pkgconfig(glib-2.0) >= 2.70
BuildRequires:  pkgconfig(libpcre2-32)
BuildRequires:  libspeechd-devel
BuildRequires:  cargo
BuildRequires:  rust >= 1.88
BuildRequires:  patchelf
BuildRequires:  python3
BuildRequires:  fdupes
Requires:       speech-dispatcher
Recommends:     audiocpp-tts-model-kokoro-mul
ExclusiveArch:  x86_64

%description
Resident Speech Dispatcher audiocpp module with private audio.cpp, eSpeak NG
and Zyphra text normalization libraries. CPU-only Kokoro support is optional;
install the separately licensed model package and explicitly select audiocpp.
Installation does not change the Piper default or replace distro libraries.

%prep
%setup -q -a 1 -a 2 -a 3 -a 5
cp %{SOURCE4} .
# These are the dependency patches shipped by linux-tts v0.1.3 itself.
for p in $(cat packaging/audiocpp-tts/debian/patches/series); do
    patch -d audio-src -p1 < packaging/audiocpp-tts/debian/patches/$p
done
mkdir -p zyphra-src/.cargo
cat > zyphra-src/.cargo/config.toml <<'EOF'
[source.crates-io]
replace-with = "vendored"
[source.vendored]
directory = "vendor"
[net]
offline = true
EOF

%build
export CFLAGS="%{optflags}"
export CXXFLAGS="%{optflags}"
# Factory has no Sonic development package. Link a private static copy; never
# expose a replacement distro SONAME or add a system-wide library.
mkdir -p local-sonic
cc %{optflags} -fPIC -c sonic-src/sonic.c -o local-sonic/sonic.o
ar rcs local-sonic/libsonic.a local-sonic/sonic.o
cmake -S espeak-ng-* -B espeak-build -G Ninja \
  -DCMAKE_BUILD_TYPE=RelWithDebInfo -DCMAKE_INSTALL_PREFIX=%{priv}/espeak-ng \
  -DCMAKE_INSTALL_LIBDIR=lib -DBUILD_SHARED_LIBS=ON -DENABLE_TESTS=OFF \
  -DUSE_ASYNC=OFF -DUSE_MBROLA=OFF -DUSE_LIBPCAUDIO=OFF \
  -DUSE_LIBSONIC=OFF -DUSE_SPEECHPLAYER=OFF -DCMAKE_INSTALL_RPATH='\$ORIGIN/../lib'
cmake --build espeak-build -j2
DESTDIR=$PWD/stage cmake --install espeak-build
cmake -S audio-src -B audio-build -G Ninja \
  -DCMAKE_BUILD_TYPE=RelWithDebInfo -DAUDIOCPP_VERSION=0.9.8 \
  -DAUDIOCPP_BUILD_C_API=ON -DAUDIOCPP_MODEL_SET=custom \
  -DAUDIOCPP_MODELS='kokoro_tts;silero_stress' \
  -DENGINE_ENABLE_VULKAN=OFF -DENGINE_ENABLE_CPU_ALL_VARIANTS=ON \
  -DENGINE_ENABLE_NATIVE_CPU=OFF \
  -DAUDIOCPP_BUILD_NATIVE_MODEL_MANAGER=OFF -DAUDIOCPP_BUILD_SERVER_FRONTENDS=OFF
cmake --build audio-build --target audiocpp -j2
cd zyphra-src
export CARGO_PROFILE_RELEASE_LTO=false
export CARGO_PROFILE_RELEASE_STRIP=none
export CARGO_PROFILE_RELEASE_CODEGEN_UNITS=16
export CARGO_PROFILE_RELEASE_OPT_LEVEL=2
cargo rustc --release --frozen --lib --features capi --crate-type cdylib -j2 -- \
  -C debuginfo=2 -C link-arg=-Wl,-soname,libzyphra_textnorm.so.0 \
  -C link-arg=-Wl,-z,relro,-z,now
cd ..
mkdir -p local-pc
cat > local-pc/audiocpp.pc <<EOF
prefix=$PWD/audio-src
libdir=$PWD/audio-build/bin
includedir=$PWD/audio-src/include
Name: audiocpp
Description: Private audio.cpp
Version: 0.9.8
Libs: -L$PWD/audio-build/bin -laudiocpp
Cflags: -I$PWD/audio-src/include
EOF
cat > local-pc/espeak-ng.pc <<EOF
prefix=$PWD/stage%{priv}/espeak-ng
libdir=$PWD/stage%{priv}/espeak-ng/lib
includedir=$PWD/stage%{priv}/espeak-ng/include
Name: espeak-ng
Description: Private eSpeak NG
Version: 1.53.0
Libs: -L$PWD/stage%{priv}/espeak-ng/lib -lespeak-ng
Cflags: -I$PWD/stage%{priv}/espeak-ng/include
EOF
export PKG_CONFIG_PATH=$PWD/local-pc
export LIBRARY_PATH=$PWD/local-sonic
export CFLAGS="$CFLAGS -I$PWD/sonic-src"
export PATH=$PWD/stage%{priv}/espeak-ng/bin:$PATH
export LD_LIBRARY_PATH=$PWD/stage%{priv}/espeak-ng/lib:$PWD/audio-build/bin
meson setup module-build --prefix=%{_prefix} --libdir=lib --sysconfdir=%{_sysconfdir} \
  --buildtype=debugoptimized -Daudiocpp=enabled -Dsonic=enabled \
  -Dtextnorm=enabled -Daudiocpp_rpath=%{priv}/audiocpp \
  -Dzt_lib=%{priv}/libzyphra_textnorm.so.0
meson compile -C module-build -j2

%check
export LD_LIBRARY_PATH=$PWD/stage%{priv}/espeak-ng/lib:$PWD/audio-build/bin
meson test -C module-build --print-errorlogs
cd zyphra-src
ln -s libzyphra_textnorm.so target/release/libzyphra_textnorm.so.0
cc %{optflags} ../packaging/zyphra-textnorm/debian/ctest.c -Iinclude -Ltarget/release -lzyphra_textnorm -o target/ctest
LD_LIBRARY_PATH=target/release target/ctest

%install
install -d %{buildroot}%{priv}/audiocpp %{buildroot}%{priv}/kokoro/espeak-ng-data
cp -a stage%{priv}/espeak-ng %{buildroot}%{priv}/
# Runtime only: no private compiler headers, pkgconfig files, CLI or man pages.
rm -rf %{buildroot}%{priv}/espeak-ng/include %{buildroot}%{priv}/espeak-ng/bin %{buildroot}%{priv}/espeak-ng/lib/pkgconfig %{buildroot}%{priv}/espeak-ng/share/man %{buildroot}%{priv}/espeak-ng/share/vim
cp -a audio-build/bin/libaudiocpp.so* audio-build/bin/libggml*.so* %{buildroot}%{priv}/audiocpp/
# Keep versioned runtime links and the CPU backend plugins, not linker-only links.
rm %{buildroot}%{priv}/audiocpp/libaudiocpp.so \
   %{buildroot}%{priv}/audiocpp/libggml.so \
   %{buildroot}%{priv}/audiocpp/libggml-base.so \
   %{buildroot}%{priv}/espeak-ng/lib/libespeak-ng.so
install -m755 module-build/sd_audiocpp %{buildroot}%{priv}/
install -m755 module-build/libespeak-guard.so.0 %{buildroot}%{priv}/
install -m755 zyphra-src/target/release/libzyphra_textnorm.so %{buildroot}%{priv}/libzyphra_textnorm.so.0
patchelf --set-rpath '%{priv}/audiocpp:%{priv}/espeak-ng/lib' %{buildroot}%{priv}/sd_audiocpp
patchelf --set-rpath '%{priv}/espeak-ng/lib' %{buildroot}%{priv}/libespeak-guard.so.0
for f in %{buildroot}%{priv}/audiocpp/*.so*; do
    test -L "$f" || patchelf --set-rpath '$ORIGIN' "$f"
done
cp -a kokoro/misaki %{buildroot}%{priv}/kokoro/
# Relative links retain private eSpeak data paths across the build/install boundary.
for f in %{buildroot}%{priv}/espeak-ng/share/espeak-ng-data/*; do
    ln -s ../../espeak-ng/share/espeak-ng-data/$(basename "$f") %{buildroot}%{priv}/kokoro/espeak-ng-data/
done
install -m644 module-build/ru-kokoro_dict %{buildroot}%{priv}/kokoro/espeak-ng-data/
install -d %{buildroot}%{priv}/kokoro/espeak-ng-data/lang/zle
# lang is a link; ru-kokoro is optional for this English Kokoro package.
install -D -m644 audiocpp/audiocpp.conf %{buildroot}%{_sysconfdir}/speech-dispatcher/modules/audiocpp.conf
cat >> %{buildroot}%{_sysconfdir}/speech-dispatcher/modules/audiocpp.conf <<'EOF'

# Access OS private CPU-only stack; installing does not select this module.
AudiocppKokoroData "%{priv}/kokoro"
AudiocppBackend "cpu"
EOF
# Collect dependency licence texts and notices without losing their directory names.
mkdir -p licenses/audio licenses/zyphra licenses/espeak
mkdir -p licenses/sonic
cp sonic-src/COPYING sonic-src/README licenses/sonic/
cp audio-src/LICENSE licenses/audio/
cp packaging/audiocpp-tts/debian/copyright licenses/audio/COPYRIGHT
cp -a zyphra-src/LICENSE zyphra-src/NOTICE zyphra-src/licenses licenses/zyphra/
cp espeak-ng-*/COPYING* licenses/espeak/
cp debian/copyright licenses/linux-tts-COPYRIGHT
# Keep notices from each vendored component and crate, not only top-level licences.
python3 - <<'PY'
from pathlib import Path
import shutil
for source, target in [('audio-src/external', 'licenses/audio/external'),
                       ('zyphra-src/vendor', 'licenses/zyphra/vendor')]:
    source = Path(source)
    for path in source.rglob('*'):
        if path.is_file() and path.name.upper().startswith(('LICENSE', 'COPYING', 'NOTICE')):
            dest = Path(target) / path.relative_to(source)
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(path, dest)
PY
%fdupes %{buildroot}%{priv}
# Install notices before deduplication; %%license's later cp would lose hardlinks.
install -d %{buildroot}%{_datadir}/licenses/%{name}
cp -a licenses %{buildroot}%{_datadir}/licenses/%{name}/
%fdupes %{buildroot}%{_datadir}/licenses/%{name}

# Required SUSE shared-library lifecycle hooks. No private path is added to
# ld.so.conf, and these libraries remain outside the system loader search path.
%post -p /sbin/ldconfig
%postun -p /sbin/ldconfig

%files
%license LICENSE LICENSING.md
%license %{_datadir}/licenses/%{name}/licenses
%doc README.SUSE
%dir %{priv}
%{priv}/audiocpp
%{priv}/espeak-ng
%{priv}/kokoro
%{priv}/sd_audiocpp
%{priv}/libespeak-guard.so.0
%{priv}/libzyphra_textnorm.so.0
%dir %{_sysconfdir}/speech-dispatcher
%dir %{_sysconfdir}/speech-dispatcher/modules
%config(noreplace) %{_sysconfdir}/speech-dispatcher/modules/audiocpp.conf

%changelog
