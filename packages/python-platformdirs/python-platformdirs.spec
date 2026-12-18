%global python3_pkgversion 3.12
%global __python3 /usr/bin/python3.12

# Created by pyp2rpm-3.3.8
%global pypi_name platformdirs

Name:           python%{python3_pkgversion}-%{pypi_name}
Version:        4.15.1
Release:        1%{?dist}
Summary:        A small Python module for determining appropriate platform-specific dirs, e

License:        MIT
URL:            https://github.com/platformdirs/platformdirs
Source0:        https://files.pythonhosted.org/packages/source/p/%{pypi_name}/%{pypi_name}-%{version}.tar.gz
BuildArch:      noarch

BuildRequires:  python%{python3_pkgversion}-devel
BuildRequires:  python%{python3_pkgversion}-hatchling
BuildRequires:  python%{python3_pkgversion}-hatch_fancy_pypi_readme
BuildRequires:  python%{python3_pkgversion}-hatch_vcs
BuildRequires:  python%{python3_pkgversion}-sbom
BuildRequires:  python%{python3_pkgversion}-pip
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
* Wed Dec 16 04:16:59 UTC 2026 Foreman Packaging Automation <packaging@theforeman.org> - 4.15.1-1
- Update to 4.15.1

* Sun Dec 13 04:21:27 UTC 2026 Foreman Packaging Automation <packaging@theforeman.org> - 4.14.10-1
- Update to 4.14.10
- Add the SBOM build requirement and generate requirements from pyproject.toml

* Thu Nov  5 21:19:57 UTC 2026 Foreman Packaging Automation <packaging@theforeman.org> - 4.14.5-1
- Update to 4.14.5

* Fri Oct 30 20:36:41 UTC 2026 Foreman Packaging Automation <packaging@theforeman.org> - 4.14.0-1
- Update to 4.14.0
- Add the hatch-fancy-pypi-readme build requirement.

* Sun Oct 18 04:26:08 UTC 2026 Foreman Packaging Automation <packaging@theforeman.org> - 4.13.4-1
- Update to 4.13.4

* Wed Oct 14 04:29:04 UTC 2026 Foreman Packaging Automation <packaging@theforeman.org> - 4.13.0-1
- Update to 4.13.0

* Sun Sep 20 04:26:59 UTC 2026 Foreman Packaging Automation <packaging@theforeman.org> - 4.11.11-1
- Update to 4.11.11

* Fri Sep 18 14:13:17 UTC 2026 Foreman Packaging Automation <packaging@theforeman.org> - 4.11.10-1
- Update to 4.11.10

* Wed Sep  9 04:27:58 UTC 2026 Foreman Packaging Automation <packaging@theforeman.org> - 4.11.8-1
- Update to 4.11.8

* Thu Sep  3 21:40:16 UTC 2026 Foreman Packaging Automation <packaging@theforeman.org> - 4.11.7-1
- Update to 4.11.7

* Sun Aug 30 04:26:27 UTC 2026 Foreman Packaging Automation <packaging@theforeman.org> - 4.11.5-1
- Update to 4.11.5

* Thu Aug 27 11:20:26 UTC 2026 Foreman Packaging Automation <packaging@theforeman.org> - 4.11.4-1
- Update to 4.11.4

* Tue Aug 11 2026 Foreman Packaging Automation <packaging@theforeman.org> - 4.11.2-1
- Update to 4.11.2

* Sun Aug 09 2026 Foreman Packaging Automation <packaging@theforeman.org> - 4.11.1-1
- Update to 4.11.1

* Tue Jul 28 2026 Odilon Sousa <osousa@redhat.com> - 4.10.0-2
- Bump release for EL10 rebuild

* Wed Jun 10 2026 Foreman Packaging Automation <packaging@theforeman.org> - 4.10.0-1
- Update to 4.10.0

* Wed Apr 15 2026 Foreman Packaging Automation <packaging@theforeman.org> - 4.9.6-1
- Update to 4.9.6

* Sun Mar 22 2026 Foreman Packaging Automation <packaging@theforeman.org> - 4.9.4-1
- Update to 4.9.4

* Sun Jan 18 2026 Foreman Packaging Automation <packaging@theforeman.org> - 4.5.1-1
- Update to 4.5.1

* Sun Nov 30 2025 Foreman Packaging Automation <packaging@theforeman.org> - 4.5.0-1
- Update to 4.5.0

* Fri May 09 2025 Foreman Packaging Automation <packaging@theforeman.org> - 4.3.8-1
- Update to 4.3.8

* Wed Apr 30 2025 Foreman Packaging Automation <packaging@theforeman.org> - 4.3.7-1
- Update to 4.3.7

* Mon Mar 24 2025 Odilon Sousa <osousa@redhat.com> - 4.3.6-2
- Rebuild against python3.12

* Wed Sep 18 2024 Foreman Packaging Automation <packaging@theforeman.org> - 4.3.6-1
- Update to 4.3.6

* Tue Jan 16 2024 Odilon Sousa <osousa@redhat.com> - 3.10.0-5
- Remove SCL bits

* Tue Dec 12 2023 Patrick Creech <pcreech@redhat.com> - 3.10.0-4
- Rollback overzealous obsoletes

* Tue Nov 21 2023 Patrick Creech <pcreech@redhat.com> - 3.10.0-3
- Add python39 obsoletes to package

* Sat Nov 11 2023 Odilon Sousa <osousa@redhat.com> - 3.10.0-2
- Build against python 3.11

* Tue Aug 08 2023 Odilon Sousa <osousa@redhat.com> - 3.10.0-1
- Release python-platformdirs 3.10.0

* Mon Jul 24 2023 Odilon Sousa <osousa@redhat.com> - 2.6.2-1
- Initial package.
