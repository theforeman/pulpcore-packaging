%global python3_pkgversion 3.12
%global __python3 /usr/bin/python3.12

# Disable debug
%define debug_package %{nil}

# Created by pyp2rpm-3.3.3
%global pypi_name cryptography

Name:           python%{python3_pkgversion}-%{pypi_name}
Version:        51.0.1
Release:        1%{?dist}
Summary:        cryptography is a package which provides cryptographic recipes and primitives to Python developers

# BEGIN cargolock2rpm license
# package license: (BSD-3-Clause OR Apache-2.0)
# Generated from 33 vendored crates; verify against the cargo license
# summary printed in the build log. Do not edit manually.
# Distinct expressions:
# (MIT OR Apache-2.0) AND Unicode-3.0
# Apache-2.0
# Apache-2.0 OR GPL-2.0-only
# Apache-2.0 OR MIT
# Apache-2.0 WITH LLVM-exception
# BSD-3-Clause
# MIT
# MIT OR Apache-2.0
License:        (BSD-3-Clause OR Apache-2.0) AND ((MIT OR Apache-2.0) AND Unicode-3.0) AND Apache-2.0 AND (Apache-2.0 OR GPL-2.0-only) AND (Apache-2.0 OR MIT) AND (Apache-2.0 WITH LLVM-exception) AND BSD-3-Clause AND MIT AND (MIT OR Apache-2.0)
# END cargolock2rpm license
URL:            https://github.com/pyca/cryptography
Source0:        https://files.pythonhosted.org/packages/source/c/%{pypi_name}/%{pypi_name}-%{version}.tar.gz
# BEGIN cargolock2rpm sources
# Source1 (checksums manifest) is consumed by the cargolock2rpm prep macro.
# Source2 (Cargo.lock copy) is provenance/documentation only: the exact lock
# the vendoring was generated from. The build uses the sdist's own lockfile;
# any drift is caught by cargo's checksum verification against
# .cargo-checksum.json. Metadata lines are macro-named so updates don't
# touch them; the crate Sources below follow the lock resolution.
Source1: %{pypi_name}-%{version}-cargo-checksums.txt
Source2: %{pypi_name}-%{version}-Cargo.lock
Source3: https://static.crates.io/crates/asn1/asn1-0.25.1.crate
Source4: https://static.crates.io/crates/asn1_derive/asn1_derive-0.25.1.crate
Source5: https://static.crates.io/crates/base64/base64-0.23.1.crate
Source6: https://static.crates.io/crates/bitflags/bitflags-2.13.2.crate
Source7: https://static.crates.io/crates/cc/cc-1.12.0.crate
Source8: https://static.crates.io/crates/cfg-if/cfg-if-1.0.5.crate
Source9: https://static.crates.io/crates/find-msvc-tools/find-msvc-tools-0.1.16.crate
Source10: https://static.crates.io/crates/foreign-types/foreign-types-0.3.2.crate
Source11: https://static.crates.io/crates/foreign-types-shared/foreign-types-shared-0.1.1.crate
Source12: https://static.crates.io/crates/heck/heck-0.5.0.crate
Source13: https://static.crates.io/crates/itoa/itoa-1.0.19.crate
Source14: https://static.crates.io/crates/libc/libc-0.2.191.crate
Source15: https://static.crates.io/crates/once_cell/once_cell-1.21.4.crate
Source16: https://static.crates.io/crates/openssl/openssl-0.10.82.crate
Source17: https://static.crates.io/crates/openssl-macros/openssl-macros-0.1.1.crate
Source18: https://static.crates.io/crates/openssl-sys/openssl-sys-0.9.118.crate
Source19: https://static.crates.io/crates/pem/pem-4.0.0.crate
Source20: https://static.crates.io/crates/pkg-config/pkg-config-0.3.34.crate
Source21: https://static.crates.io/crates/portable-atomic/portable-atomic-1.15.0.crate
Source22: https://static.crates.io/crates/proc-macro2/proc-macro2-1.0.107.crate
Source23: https://static.crates.io/crates/pyo3/pyo3-0.30.1.crate
Source24: https://static.crates.io/crates/pyo3-build-config/pyo3-build-config-0.30.1.crate
Source25: https://static.crates.io/crates/pyo3-ffi/pyo3-ffi-0.30.1.crate
Source26: https://static.crates.io/crates/pyo3-macros/pyo3-macros-0.30.1.crate
Source27: https://static.crates.io/crates/pyo3-macros-backend/pyo3-macros-backend-0.30.1.crate
Source28: https://static.crates.io/crates/quote/quote-1.0.47.crate
Source29: https://static.crates.io/crates/self_cell/self_cell-1.3.0.crate
Source30: https://static.crates.io/crates/shlex/shlex-2.0.1.crate
Source31: https://static.crates.io/crates/syn/syn-2.0.119.crate
Source32: https://static.crates.io/crates/syn/syn-3.0.10.crate
Source33: https://static.crates.io/crates/target-lexicon/target-lexicon-0.13.6.crate
Source34: https://static.crates.io/crates/unicode-ident/unicode-ident-1.0.27.crate
Source35: https://static.crates.io/crates/vcpkg/vcpkg-0.2.15.crate
# END cargolock2rpm sources

	
BuildRequires:  python%{python3_pkgversion}-devel
BuildRequires:  python%{python3_pkgversion}-pip
BuildConflicts: python%{python3_pkgversion}-cffi = 1.11.3
BuildRequires:  python%{python3_pkgversion}-cffi >= 2.0.0
BuildRequires:  python%{python3_pkgversion}-setuptools
BuildRequires:  python%{python3_pkgversion}-setuptools-rust >= 1.7.0
BuildRequires:  python%{python3_pkgversion}-wheel
BuildRequires:  python%{python3_pkgversion}-maturin >= 1
BuildRequires:  python%{python3_pkgversion}-maturin < 2
BuildRequires:  pyproject-rpm-macros
BuildRequires:  python%{python3_pkgversion}-packaging

BuildRequires:  rust-toolset
# versioned so a repo shuffle can't satisfy it with an older macros
# package; the repo must serve a NUMERIC version (tag-style "v0.1.x" NVRs
# sort below numeric floors in rpmvercmp — the COPR builds are numeric
# since 0.1.8)
BuildRequires:  cargolock2rpm-macros >= 0.1.5
BuildRequires:  openssl-devel
BuildRequires:  gcc

Requires:       python%{python3_pkgversion}-cffi >= 2.0.0

%if 0%{?rhel} >= 10
Obsoletes: python3-%{pypi_name} < %{version}-%{release}
Provides:  python3-%{pypi_name} = %{version}-%{release}
Provides:  python3-%{pypi_name}%{?_isa} = %{version}-%{release}
%endif

%{?python_provide:%python_provide python%{python3_pkgversion}-%{pypi_name}}

%description
%{summary}



%prep
set -ex
%autosetup -p1 -n %{pypi_name}-%{version}
# Fix PEP 639 license field (RHEL 9 setuptools does not support SPDX string format)
sed -i 's/^license = "\(.*\)"/license = {text = "\1"}/' pyproject.toml
sed -i '/^license-files/d' pyproject.toml
%cargolock2rpm_prep


%build
set -ex
# link the Rust openssl bindings against the system (RHEL) OpenSSL; fail
# loudly rather than ever compiling a vendored one (parity with CS10)
export OPENSSL_NO_VENDOR=1
# maturin invokes cargo directly, so RUSTFLAGS must be exported explicitly
export RUSTFLAGS="%{build_rustflags}"
%pyproject_wheel
# generate cargo-vendor.txt after the Rust build step (packaging guidelines:
# the build section, not prep)
%cargo_vendor_manifest
# bundled-crate license inventory: summary goes to the build log, the
# full expression to LICENSE.dependencies (rust2rpm-style; texts are
# still shipped inside the vendored crates themselves)
%{cargo_license_summary}
%{cargo_license} > LICENSE.dependencies


%install
set -ex
%pyproject_install

%files -n python%{python3_pkgversion}-%{pypi_name}
%license cargo-vendor.txt
%license LICENSE.dependencies
%{python3_sitearch}/%{pypi_name}
%{python3_sitearch}/%{pypi_name}-%{version}.dist-info/


%changelog
* Fri Dec 18 2026 Foreman Packaging Automation <packaging@theforeman.org> - 51.0.1-1
- Update to 51.0.1
- Switch to per-crate Cargo vendoring with verified sources
- Add EL9 BuildRequires needed by pyproject file-list processing
- Drop exclusions for files absent from the installed wheel

* Fri Oct 16 18:54:30 UTC 2026 Foreman Packaging Automation <packaging@theforeman.org> - 50.0.2-1
- Update to 50.0.2

* Thu Aug 27 2026 Odilon Sousa <osousa@redhat.com> - 50.0.1-1
- Update to 50.0.1, needed for pulpcore 3.105.17's cryptography>=49.0.0,<51.0
- Regenerate vendored Rust crates for 50.0.1

* Mon Aug 24 2026 Odilon Sousa <osousa@redhat.com> - 46.0.7-3
- Add Obsoletes/Provides for python3-cryptography on RHEL 10
- Prevent file conflicts with the BaseOS-provided package

* Thu Jul 30 2026 Odilon Sousa <osousa@redhat.com> - 46.0.7-2
- Bump release for EL10 rebuild

* Wed Apr 08 2026 Foreman Packaging Automation <packaging@theforeman.org> - 46.0.7-1
- Update to 46.0.7
- Exclude docs/, tests/, CHANGELOG.rst and CONTRIBUTING.rst installed by upstream into site-packages

* Wed Apr 01 2026 Foreman Packaging Automation <packaging@theforeman.org> - 46.0.6-1
- Update to 46.0.6
- Fix PEP 639 license field in pyproject.toml for RHEL 9 setuptools

* Tue Jun 10 2025 Odilon Sousa <osousa@redhat.com> - 45.0.4-1
- Release python-cryptography 45.0.4

* Sun Jun 08 2025 Foreman Packaging Automation <packaging@theforeman.org> - 45.0.3-1
- Update to 45.0.3

* Sun Apr 27 2025 Foreman Packaging Automation <packaging@theforeman.org> - 44.0.2-1
- Update to 44.0.2

* Tue Mar 25 2025 Odilon Sousa <osousa@redhat.com> - 43.0.1-2
- Rebuild against python3.12

* Sun Sep 22 2024 Foreman Packaging Automation <packaging@theforeman.org> - 43.0.1-1
- Update to 43.0.1

* Wed Aug 07 2024 Odilon Sousa <osousa@redhat.com> - 42.0.8-1
- Release python-cryptography 42.0.8

* Fri Mar 22 2024 Odilon Sousa <osousa@redhat.com> - 42.0.5-1
- Release python-cryptography 42.0.5

* Tue Jan 30 2024 Odilon Sousa <osousa@redhat.com> - 41.0.6-1
- Release python-cryptography 41.0.6

* Tue Jan 16 2024 Odilon Sousa <osousa@redhat.com> - 38.0.4-5
- Remove SCL bits

* Tue Dec 12 2023 Patrick Creech <pcreech@redhat.com> - 38.0.4-4
- Rollback overzealous obsoletes

* Tue Nov 21 2023 Patrick Creech <pcreech@redhat.com> - 38.0.4-3
- Add python39 obsoletes to package

* Sat Nov 11 2023 Odilon Sousa <osousa@redhat.com> - 38.0.4-2
- Build against python 3.11

* Wed Jan 25 2023 Odilon Sousa <osousa@redhat.com> - 38.0.4-1
- Release python-cryptography 38.0.4

* Tue Apr 26 2022 Odilon Sousa <osousa@redhat.com> - 3.4.8-1
- Release python-cryptography 3.4.8

* Mon Sep 13 2021 Evgeni Golov - 3.1.1-1
- Release python-cryptography 3.1.1

* Wed Sep 08 2021 Evgeni Golov - 2.9.2-2
- Build against Python 3.8

* Tue Apr 28 2020 Evgeni Golov 2.9.2-1
- Update to 2.9.2

* Fri Feb 28 2020 Zach Huntington-Meath <zhunting@redhat.com> - 2.8-2
- Bump release to build for el8

* Tue Nov 19 2019 Evgeni Golov - 2.8-1
- Initial package.
