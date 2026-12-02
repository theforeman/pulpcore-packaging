%global python3_pkgversion 3.12
%global __python3 /usr/bin/python3.12

# Created by pyp2rpm-3.3.3
%global pypi_name pyOpenSSL
%global srcname pyopenssl

Name:           python%{python3_pkgversion}-%{pypi_name}
Version:        26.5.1
Release:        1%{?dist}
Summary:        Python wrapper module around the OpenSSL library

License:        Apache License, Version 2.0
URL:            https://pyopenssl.org/
Source0:        https://files.pythonhosted.org/packages/source/p/%{srcname}/%{srcname}-%{version}.tar.gz
BuildArch:      noarch

BuildRequires:  python%{python3_pkgversion}-devel
BuildRequires:  python%{python3_pkgversion}-setuptools


Requires:       python%{python3_pkgversion}-cryptography >= 49.0.0
Requires:       python%{python3_pkgversion}-cryptography < 52
Requires:       python%{python3_pkgversion}-typing-extensions >= 4.9

%{?python_provide:%python_provide python%{python3_pkgversion}-%{pypi_name}}

%description
%{summary}


%prep
set -ex
%autosetup -n %{srcname}-%{version}
# Remove bundled egg-info
rm -rf %{pypi_name}.egg-info


%build
set -ex
%py3_build


%install
set -ex
%py3_install


%files -n python%{python3_pkgversion}-%{pypi_name}
%license LICENSE
%doc README.rst
%{python3_sitelib}/OpenSSL
%{python3_sitelib}/%{pypi_name}-%{version}-py%{python3_version}.egg-info


%changelog
* Wed Dec  2 04:24:05 UTC 2026 Foreman Packaging Automation <packaging@theforeman.org> - 26.5.1-1
- Update to 26.5.1

* Thu Aug 27 2026 Odilon Sousa <osousa@redhat.com> - 26.4.0-1
- Update to 26.4.0
- Update cryptography requirement to >= 49.0.0, < 51 (upstream pyOpenSSL 26.4.0),
  needed for pulpcore 3.105.17's cryptography>=49.0.0,<51.0

* Thu Jul 30 2026 Odilon Sousa <osousa@redhat.com> - 26.2.0-2
- Bump release for EL10 rebuild

* Wed May 06 2026 Foreman Packaging Automation <packaging@theforeman.org> - 26.2.0-1
- Update to 26.2.0

* Sun Apr 26 2026 Foreman Packaging Automation <packaging@theforeman.org> - 26.1.0-1
- Update to 26.1.0

* Tue Apr 07 2026 Odilon Sousa <osousa@redhat.com> - 26.0.0-2
- Update cryptography requirement to >= 46.0.0, < 47 (upstream pyOpenSSL 26.0.0)

* Wed Apr 01 2026 Foreman Packaging Automation <packaging@theforeman.org> - 26.0.0-1
- Update to 26.0.0

* Wed Jun 11 2025 Odilon Sousa <osousa@redhat.com> - 25.1.0-2
- Update python-cryptography requirements

* Sun May 18 2025 Foreman Packaging Automation <packaging@theforeman.org> - 25.1.0-1
- Update to 25.1.0

* Sun May 04 2025 Foreman Packaging Automation <packaging@theforeman.org> - 25.0.0-1
- Update to 25.0.0

* Tue Mar 25 2025 Odilon Sousa <osousa@redhat.com> - 24.3.0-2
- Rebuild against python3.12

* Wed Dec 11 2024 Foreman Packaging Automation <packaging@theforeman.org> - 24.3.0-1
- Update to 24.3.0

* Thu Nov 14 2024 Odilon Sousa <osousa@redhat.com> - 24.2.1-2
- Update requirement for cryptography

* Wed Sep 18 2024 Foreman Packaging Automation <packaging@theforeman.org> - 24.2.1-1
- Update to 24.2.1

* Tue Mar 26 2024 Odilon Sousa <osousa@redhat.com> - 24.1.0-1
- Release python-pyOpenSSL 24.1.0

* Wed Jan 31 2024 Odilon Sousa <osousa@redhat.com> - 23.3.0-1
- Release python-pyOpenSSL 23.3.0

* Tue Jan 16 2024 Odilon Sousa <osousa@redhat.com> - 22.1.0-5
- Remove SCL bits

* Tue Dec 12 2023 Patrick Creech <pcreech@redhat.com> - 22.1.0-4
- Rollback overzealous obsoletes

* Tue Nov 21 2023 Patrick Creech <pcreech@redhat.com> - 22.1.0-3
- Add python39 obsoletes to package

* Sat Nov 11 2023 Odilon Sousa <osousa@redhat.com> - 22.1.0-2
- Build against python 3.11

* Tue Feb 14 2023 Odilon Sousa <osousa@redhat.com> - 22.1.0-1
- Release python-pyOpenSSL 22.1.0

* Fri Apr 22 2022 Yanis Guenane <yguenane@redhat.com> - 19.1.0-3
- Build against python 3.9

* Wed Sep 08 2021 Evgeni Golov - 19.1.0-2
- Build against Python 3.8

* Thu Apr 30 2020 Evgeni Golov - 19.1.0-1
- Initial package.
