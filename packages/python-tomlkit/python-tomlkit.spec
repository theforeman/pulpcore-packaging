%global python3_pkgversion 3.12
%global __python3 /usr/bin/python3.12
%global pypi_name tomlkit

Name:           python%{python3_pkgversion}-%{pypi_name}
Version:        0.15.3
Release:        1%{?dist}
Summary:        Style preserving TOML library

# Check if the automatically generated License and its spelling is correct for Fedora
# https://docs.fedoraproject.org/en-US/packaging-guidelines/LicensingGuidelines/
License:        MIT
URL:            https://github.com/sdispater/tomlkit
Source:         https://files.pythonhosted.org/packages/source/t/%{pypi_name}/%{pypi_name}-%{version}.tar.gz

BuildArch:      noarch
BuildRequires:  python%{python3_pkgversion}-devel
BuildRequires:  python%{python3_pkgversion}-pip
BuildRequires:  python%{python3_pkgversion}-poetry_core
BuildRequires:  python%{python3_pkgversion}-tomli

%{?python_provide:%python_provide python%{python3_pkgversion}-%{pypi_name}}

%description
%{summary}


%prep
set -ex
%autosetup -n %{pypi_name}-%{version}


%generate_buildrequires
%pyproject_buildrequires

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
* Mon Dec 14 2026 Odilon Sousa <osousa@redhat.com> - 0.15.3-1
- Add generated BuildRequires because EL9 AppStream pyproject macros do not require python3.12-packaging

* Sun Dec 13 04:21:08 UTC 2026 Foreman Packaging Automation <packaging@theforeman.org> - 0.15.3-1
- Update to 0.15.3

* Sun Oct 18 04:26:16 UTC 2026 Foreman Packaging Automation <packaging@theforeman.org> - 0.15.2-1
- Update to 0.15.2

* Tue Aug 11 2026 Foreman Packaging Automation <packaging@theforeman.org> - 0.15.1-1
- Update to 0.15.1

* Tue Jul 28 2026 Odilon Sousa <osousa@redhat.com> - 0.15.0-2
- Bump release for EL10 rebuild

* Wed Jun 10 2026 Foreman Packaging Automation <packaging@theforeman.org> - 0.15.0-1
- Update to 0.15.0

* Sun Jan 18 2026 Foreman Packaging Automation <packaging@theforeman.org> - 0.14.0-1
- Update to 0.14.0

* Sun Jun 15 2025 Foreman Packaging Automation <packaging@theforeman.org> - 0.13.3-1
- Update to 0.13.3

* Tue Mar 25 2025 Odilon Sousa <osousa@redhat.com> - 0.13.2-2
- Rebuild against python3.12

* Wed Mar 05 2025 Foreman Packaging Automation <packaging@theforeman.org> - 0.13.2-1
- Update to 0.13.2

* Tue Dec 12 2023 Patrick Creech <pcreech@redhat.com> - 0.11.4-4
- Rollback overzealous obsoletes

* Tue Nov 21 2023 Patrick Creech <pcreech@redhat.com> - 0.11.4-3
- Add python39 obsoletes to package

* Sat Nov 11 2023 Odilon Sousa <osousa@redhat.com> - 0.11.4-2
- Build against python 3.11

* Tue Jul 25 2023 Odilon Sousa - 0.11.4-1
- Initial package.