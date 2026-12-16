%global python3_pkgversion 3.12
%global __python3 /usr/bin/python3.12


# Created by pyp2rpm-3.3.3
%global pypi_name pyparsing

Name:           python%{python3_pkgversion}-%{pypi_name}
Version:        3.3.4
Release:        1%{?dist}
Summary:        Python parsing module

License:        MIT License
URL:            https://github.com/pyparsing/pyparsing/
Source0:        https://files.pythonhosted.org/packages/source/p/%{pypi_name}/%{pypi_name}-%{version}.tar.gz

BuildArch:      noarch
BuildRequires:  python%{python3_pkgversion}-devel
BuildRequires:  python%{python3_pkgversion}-flit_core
BuildRequires:  python%{python3_pkgversion}-pip
BuildRequires:  pyproject-rpm-macros


%{?python_provide:%python_provide python%{python3_pkgversion}-%{pypi_name}}

%description
%{summary}


%generate_buildrequires
%pyproject_buildrequires -R


%prep
set -ex
%autosetup -n %{pypi_name}-%{version}
# Fix PEP 639 license field (RHEL 9 pip does not support SPDX string format)
sed -i 's/^license = \"\(.*\)\"/license = {text = \"\1\"}/' pyproject.toml
sed -i '/^license-files/d' pyproject.toml


%build
set -ex
%pyproject_wheel


%install
set -ex
%pyproject_install

%files -n python%{python3_pkgversion}-%{pypi_name}
%{python3_sitelib}/%{pypi_name}
%{python3_sitelib}/%{pypi_name}-%{version}.dist-info/

%changelog
* Wed Dec 16 04:17:27 UTC 2026 Foreman Packaging Automation <packaging@theforeman.org> - 3.3.4-1
- Update to 3.3.4
- Generate build requirements with %pyproject_buildrequires, including packaging
- Require the underscore-named Flit Core RPM to avoid the legacy package conflict

* Wed Oct 14 04:28:53 UTC 2026 Foreman Packaging Automation <packaging@theforeman.org> - 3.3.3-1
- Update to 3.3.3

* Fri Jul 24 2026 Odilon Sousa <osousa@redhat.com> - 3.3.2-2
- Bump release for EL10 rebuild

* Wed Apr 15 2026 Foreman Packaging Automation <packaging@theforeman.org> - 3.3.2-1
- Update to 3.3.2

* Wed Apr 01 2026 Foreman Packaging Automation <packaging@theforeman.org> - 3.2.5-1
- Update to 3.2.5
- Fix PEP 639 license field for RHEL 9 pip compatibility

* Sun Apr 27 2025 Foreman Packaging Automation <packaging@theforeman.org> - 3.2.1-1
- Update to 3.2.1

* Tue Mar 18 2025 Odilon Sousa <osousa@redhat.com> - 3.1.4-3
- Change Requirements and Provides location in the specfile

* Mon Mar 17 2025 Odilon Sousa <osousa@redhat.com> - 3.1.4-2
- Rebuild python-pyparsing against python3.12

* Thu Oct 03 2024 Foreman Packaging Automation <packaging@theforeman.org> - 3.1.4-1
- Update to 3.1.4

* Tue Jan 16 2024 Odilon Sousa <osousa@redhat.com> - 3.1.1-4
- Remove SCL bits

* Tue Dec 12 2023 Patrick Creech <pcreech@redhat.com> - 3.1.1-3
- Rollback overzealous obsoletes

* Tue Nov 21 2023 Patrick Creech <pcreech@redhat.com> - 3.1.1-2
- Add python39 obsoletes to package

* Tue Nov 14 2023 Odilon Sousa <osousa@redhat.com> - 3.1.1-1
- Release python-pyparsing 3.1.1

* Sat Nov 11 2023 Odilon Sousa <osousa@redhat.com> - 2.4.7-4
- Build against python 3.11

* Fri Apr 22 2022 Yanis Guenane <yguenane@redhat.com> - 2.4.7-3
- Build against python 3.9

* Mon Sep 06 2021 Evgeni Golov - 2.4.7-2
- Build against Python 3.8

* Tue Apr 14 2020 Evgeni Golov 2.4.7-1
- Update to 2.4.7

* Fri Feb 28 2020 Zach Huntington-Meath <zhunting@redhat.com> - 2.4.6-2
- Bump release to build for el8

* Mon Jan 06 2020 Evgeni Golov 2.4.6-1
- Update to 2.4.6

* Mon Nov 18 2019 Evgeni Golov - 2.4.5-1
- Initial package.
