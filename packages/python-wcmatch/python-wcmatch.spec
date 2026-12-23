%global python3_pkgversion 3.12
%global __python3 /usr/bin/python3.12

# Created by pyp2rpm-3.3.3
%global pypi_name wcmatch

Name:           python%{python3_pkgversion}-%{pypi_name}
Version:        13.0.2
Release:        1%{?dist}
Summary:        Wildcard/glob file name matcher

License:        MIT License
URL:            https://github.com/facelessuser/wcmatch
Source0:        https://files.pythonhosted.org/packages/source/w/%{pypi_name}/%{pypi_name}-%{version}.tar.gz
BuildArch:      noarch

BuildRequires:  python%{python3_pkgversion}-devel
BuildRequires:  python%{python3_pkgversion}-pip
BuildRequires:  python%{python3_pkgversion}-hatchling
BuildRequires:  python%{python3_pkgversion}-tomli

Requires:       python%{python3_pkgversion}-bracex >= 3.4

%{?python_provide:%python_provide python%{python3_pkgversion}-%{pypi_name}}

%description
%{summary}


%prep
set -ex
%autosetup -n %{pypi_name}-%{version}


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
* Wed Dec 23 04:19:01 UTC 2026 Foreman Packaging Automation <packaging@theforeman.org> - 13.0.2-1
- Update to 13.0.2

* Wed Dec 16 04:17:11 UTC 2026 Foreman Packaging Automation <packaging@theforeman.org> - 13.0.1-1
- Update to 13.0.1

* Sun Dec 13 04:21:13 UTC 2026 Foreman Packaging Automation <packaging@theforeman.org> - 13.0-1
- Update to 13.0

* Mon Nov  9 11:45:59 UTC 2026 Foreman Packaging Automation <packaging@theforeman.org> - 12.0.1-1
- Update to 12.0.1

* Fri Oct 30 13:52:56 UTC 2026 Foreman Packaging Automation <packaging@theforeman.org> - 11.2-1
- Update to 11.2

* Wed Oct 14 04:28:42 UTC 2026 Foreman Packaging Automation <packaging@theforeman.org> - 11.1-1
- Update to 11.1

* Thu Aug 27 11:20:27 UTC 2026 Foreman Packaging Automation <packaging@theforeman.org> - 11.0.1-1
- Update to 11.0.1

* Sun Aug 09 2026 Foreman Packaging Automation <packaging@theforeman.org> - 11.0-1
- Update to 11.0

* Thu Jul 30 2026 Odilon Sousa <osousa@redhat.com> - 10.2.1-2
- Bump release for EL10 rebuild

* Wed Jul 08 2026 Foreman Packaging Automation <packaging@theforeman.org> - 10.2.1-1
- Update to 10.2.1

* Sun Jun 29 2025 Foreman Packaging Automation <packaging@theforeman.org> - 10.1-1
- Update to 10.1

* Wed Mar 26 2025 Odilon Sousa <osousa@redhat.com> - 10.0-2
- Rebuild against python3.12

* Thu Oct 03 2024 Foreman Packaging Automation <packaging@theforeman.org> - 10.0-1
- Update to 10.0

* Wed Sep 18 2024 Foreman Packaging Automation <packaging@theforeman.org> - 9.0-1
- Update to 9.0

* Tue Jan 16 2024 Odilon Sousa <osousa@redhat.com> - 8.3-6
- Remove SCL bits

* Tue Dec 12 2023 Patrick Creech <pcreech@redhat.com> - 8.3-5
- Rollback overzealous obsoletes

* Tue Nov 21 2023 Patrick Creech <pcreech@redhat.com> - 8.3-4
- Add python39 obsoletes to package

* Sat Nov 11 2023 Odilon Sousa <osousa@redhat.com> - 8.3-3
- Build against python 3.11

* Fri Apr 22 2022 Yanis Guenane <yguenane@redhat.com> - 8.3-2
- Build against python 3.9

* Wed Nov 03 2021 Odilon Sousa 8.3-1
- Update to 8.3

* Wed Sep 08 2021 Evgeni Golov - 8.2-2
- Build against Python 3.8

* Tue Jul 13 2021 Evgeni Golov 8.2-1
- Update to 8.2

* Wed Mar 31 2021 Evgeni Golov - 8.1.2-1
- Initial package.
