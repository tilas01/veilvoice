# SPDX-License-Identifier: GPL-3.0-or-later
#
# RPM spec for VeilVoice (Fedora, RHEL, openSUSE).
#
#   rpmbuild -ba packaging/rpm/veilvoice.spec \
#            --define "_sourcedir $PWD/dist" --define "vv_version 0.1.23"
#
# Builds from the published source tarball rather than repackaging a binary,
# which is what a distribution package is supposed to do: the person installing
# it gets something their own machine compiled from source they can read.

%global vv_version %{?vv_version}%{!?vv_version:0.1.23}

# The workspace's release profile strips its binaries (`strip = true` in
# Cargo.toml), so there is no debugging information for a -debuginfo package
# to carry, and rpmbuild stops on the empty list it would otherwise make.
%global debug_package %{nil}

Name:           veilvoice
Version:        %{vv_version}
Release:        1%{?dist}
Summary:        Irreversible voice de-identification, fully offline

# The whole work is GPL-3.0-or-later. Dependencies are permissive and are
# statically linked by cargo, which is compatible in that direction.
License:        GPL-3.0-or-later
URL:            https://github.com/tilas01/veilvoice
Source0:        https://github.com/tilas01/veilvoice/archive/refs/tags/v%{version}.tar.gz#/%{name}-%{version}.tar.gz

# The same short list docs/INSTALL.md gives for building from source: the
# ALSA headers, a C compiler and pkg-config. The window opens its windowing
# libraries at run time rather than linking them, so it needs no headers for
# them, and the file dialogue is the desktop portal rather than GTK.
BuildRequires:  cargo
BuildRequires:  rust >= 1.96
BuildRequires:  pkgconfig(alsa)
BuildRequires:  gcc
BuildRequires:  python3

%description
VeilVoice destroys the biometric voiceprint of a speaker: pitch, formants,
timbre, micro-timing and the melody of an accent. Neither software nor a
human listener can re-identify the speaker or reconstruct the original
voice, while the words themselves stay clean and transcribable.

It does not hide what was said. Intelligibility is preserved on purpose,
and the words remain in the output and can be transcribed. If the message
itself is sensitive, encrypt it; that is a separate problem with a
separate answer.

Fully offline by construction: there is no networking code in the project and
the build fails if an HTTP client enters the dependency graph.

%package        gui
Summary:        Desktop application for VeilVoice
Requires:       %{name} = %{version}-%{release}
# Named rather than left to the automatic dependency generator. The window
# toolkit opens this one by name at startup instead of linking against it, so
# nothing that reads a binary's linkage knows it is required: the package
# installed cleanly and the application aborted before drawing anything.
Requires:       libxkbcommon-x11

%description    gui
The VeilVoice desktop application.

%prep
%autosetup -n %{name}-%{version}

%build
# --locked: build exactly the dependency versions the project tested, rather
# than whatever resolves today. A package that silently drifts from the tested
# graph is not the software that was audited.
#
# The workspace's release profile links each program with fat LTO and one
# codegen unit, and two of those links side by side were more than a CI runner
# could hold: the build was killed (exit 137) while linking. So the two
# programs are built one after the other. Fedora's request for full debugging
# information (-Cdebuginfo=2) is withdrawn as well, since there is no
# -debuginfo package to fill (see debug_package above); a later flag wins.
export RUSTFLAGS="${RUSTFLAGS:-} -Cdebuginfo=0"
cargo build --release --locked -p veilvoice-cli
cargo build --release --locked -p veilvoice-gui

%install
install -Dpm 0755 target/release/veilvoice        %{buildroot}%{_bindir}/veilvoice
install -Dpm 0755 target/release/veilvoice-gui    %{buildroot}%{_bindir}/veilvoice-gui
install -Dpm 0644 shared-assets/icon.png                 %{buildroot}%{_datadir}/icons/hicolor/256x256/apps/veilvoice.png
install -Dpm 0644 packaging/veilvoice.desktop     %{buildroot}%{_datadir}/applications/veilvoice.desktop

# Manual pages, generated from each binary's own `--help`. Written out by hand
# they would be a second description of the interface, kept in step with the
# first by nothing but attention.
python3 tools/release/manpage.py target/release/veilvoice \
    %{buildroot}%{_mandir}/man1/veilvoice.1
python3 tools/release/manpage.py target/release/veilvoice-gui \
    %{buildroot}%{_mandir}/man1/veilvoice-gui.1 \
    --summary "the VeilVoice desktop application"

%check
# Two jobs, for the same reason as above: every test program is a fat-LTO link.
# The two builder tests read the commit of a git checkout, and a source
# tarball has none, so they cannot pass here; CI runs them on every push.
cargo test --release --locked --workspace -j 2 -- \
    --skip builder::tests::the_release_environment_is_reproduced_rather_than_approximated \
    --skip builder::tests::the_settings_are_shown_rather_than_applied_silently

%files
%license LICENSE
%doc README.md docs/
%{_bindir}/veilvoice
%{_mandir}/man1/veilvoice.1*

%files gui
%{_bindir}/veilvoice-gui
%{_mandir}/man1/veilvoice-gui.1*
%{_datadir}/icons/hicolor/256x256/apps/veilvoice.png
%{_datadir}/applications/veilvoice.desktop

%changelog
* Tue Nov 10 2026 tilas01 <tilas01@users.noreply.github.com> - 0.1.23-1
- See CHANGELOG.md in the source for what changed in this release.

* Wed Sep 16 2026 tilas01 <tilas01@users.noreply.github.com> - 0.1.22-1
- See CHANGELOG.md in the source for what changed in this release.

* Thu Sep 10 2026 tilas01 <tilas01@users.noreply.github.com> - 0.1.21-1
- See CHANGELOG.md in the source for what changed in this release.

* Tue Sep 08 2026 tilas01 <tilas01@users.noreply.github.com> - 0.1.20-1
- See CHANGELOG.md in the source for what changed in this release.

* Mon Sep 07 2026 tilas01 <tilas01@users.noreply.github.com> - 0.1.19-1
- See CHANGELOG.md in the source for what changed in this release.

* Thu Sep 03 2026 tilas01 <tilas01@users.noreply.github.com> - 0.1.18-1
- See CHANGELOG.md in the source for what changed in this release.

* Wed Sep 02 2026 tilas01 <tilas01@users.noreply.github.com> - 0.1.17-1
- See CHANGELOG.md in the source for what changed in this release.

* Tue Sep 01 2026 tilas01 <tilas01@users.noreply.github.com> - 0.1.16-1
- See CHANGELOG.md in the source for what changed in this release.

* Mon Aug 31 2026 tilas01 <tilas01@users.noreply.github.com> - 0.1.15-1
- See CHANGELOG.md in the source for what changed. The newest entry here is
- compared against the workspace version by the site suite.
* Fri Aug 28 2026 tilas01 <tilas01@users.noreply.github.com> - 0.1.14-1
- See CHANGELOG.md in the source for what changed. The newest entry here is
- compared against the workspace version by the site suite, so it cannot go
- five releases stale again without the build failing.
* Tue Aug 18 2026 tilas01 <tilas01@users.noreply.github.com> - 0.1.9-1
- Search across the repository and website, a portable verifier, install scripts.
