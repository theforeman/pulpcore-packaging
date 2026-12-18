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

License:        BSD or Apache License, Version 2.0
URL:            https://github.com/pyca/cryptography
Source0:        https://files.pythonhosted.org/packages/source/c/%{pypi_name}/%{pypi_name}-%{version}.tar.gz
# BEGIN cargolock2rpm sources
Source1: https://static.crates.io/crates/asn1/asn1-0.25.1.crate
Source2: https://static.crates.io/crates/asn1_derive/asn1_derive-0.25.1.crate
Source3: https://static.crates.io/crates/base64/base64-0.23.1.crate
Source4: https://static.crates.io/crates/bitflags/bitflags-2.13.2.crate
Source5: https://static.crates.io/crates/cc/cc-1.12.0.crate
Source6: https://static.crates.io/crates/cfg-if/cfg-if-1.0.5.crate
Source7: https://static.crates.io/crates/find-msvc-tools/find-msvc-tools-0.1.16.crate
Source8: https://static.crates.io/crates/foreign-types/foreign-types-0.3.2.crate
Source9: https://static.crates.io/crates/foreign-types-shared/foreign-types-shared-0.1.1.crate
Source10: https://static.crates.io/crates/heck/heck-0.5.0.crate
Source11: https://static.crates.io/crates/itoa/itoa-1.0.19.crate
Source12: https://static.crates.io/crates/libc/libc-0.2.191.crate
Source13: https://static.crates.io/crates/once_cell/once_cell-1.21.4.crate
Source14: https://static.crates.io/crates/openssl/openssl-0.10.82.crate
Source15: https://static.crates.io/crates/openssl-macros/openssl-macros-0.1.1.crate
Source16: https://static.crates.io/crates/openssl-sys/openssl-sys-0.9.118.crate
Source17: https://static.crates.io/crates/pem/pem-4.0.0.crate
Source18: https://static.crates.io/crates/pkg-config/pkg-config-0.3.34.crate
Source19: https://static.crates.io/crates/portable-atomic/portable-atomic-1.15.0.crate
Source20: https://static.crates.io/crates/proc-macro2/proc-macro2-1.0.107.crate
Source21: https://static.crates.io/crates/pyo3/pyo3-0.30.1.crate
Source22: https://static.crates.io/crates/pyo3-build-config/pyo3-build-config-0.30.1.crate
Source23: https://static.crates.io/crates/pyo3-ffi/pyo3-ffi-0.30.1.crate
Source24: https://static.crates.io/crates/pyo3-macros/pyo3-macros-0.30.1.crate
Source25: https://static.crates.io/crates/pyo3-macros-backend/pyo3-macros-backend-0.30.1.crate
Source26: https://static.crates.io/crates/quote/quote-1.0.47.crate
Source27: https://static.crates.io/crates/self_cell/self_cell-1.3.0.crate
Source28: https://static.crates.io/crates/shlex/shlex-2.0.1.crate
Source29: https://static.crates.io/crates/syn/syn-2.0.119.crate
Source30: https://static.crates.io/crates/syn/syn-3.0.10.crate
Source31: https://static.crates.io/crates/target-lexicon/target-lexicon-0.13.6.crate
Source32: https://static.crates.io/crates/unicode-ident/unicode-ident-1.0.27.crate
Source33: https://static.crates.io/crates/vcpkg/vcpkg-0.2.15.crate
Source34: python-cryptography-51.0.1-cargo-checksums.txt
Source35: python-cryptography-51.0.1-Cargo.lock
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
BuildRequires:  cargolock2rpm-macros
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
%pyproject_wheel
%cargo_vendor_manifest


%install
set -ex
%pyproject_install

%files -n python%{python3_pkgversion}-%{pypi_name}
%license cargo-vendor.txt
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
