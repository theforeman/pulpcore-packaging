%global python3_pkgversion 3.12
%global __python3 /usr/bin/python3.12

# Created by pyp2rpm-3.3.7
%global pypi_name soupsieve

Name:           python%{python3_pkgversion}-%{pypi_name}
Version:        4.1.6
Release:        1%{?dist}
Summary:        A modern CSS selector implementation for Beautiful Soup

License:        MIT License
URL:            https://github.com/facelessuser/soupsieve
Source0:        https://files.pythonhosted.org/packages/source/s/%{pypi_name}/%{pypi_name}-%{version}.tar.gz
BuildArch:      noarch

BuildRequires:  python%{python3_pkgversion}-devel
BuildRequires:  python%{python3_pkgversion}-pip
BuildRequires:  python%{python3_pkgversion}-hatchling
BuildRequires:  python%{python3_pkgversion}-tomli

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
* Wed Dec 23 04:18:28 UTC 2026 Foreman Packaging Automation <packaging@theforeman.org> - 4.1.6-1
- Update to 4.1.6

* Sun Dec 13 04:21:15 UTC 2026 Foreman Packaging Automation <packaging@theforeman.org> - 4.1.5-1
- Update to 4.1.5

* Tue Nov 10 11:43:02 UTC 2026 Foreman Packaging Automation <packaging@theforeman.org> - 4.1-1
- Update to 4.1

* Mon Nov  9 11:46:06 UTC 2026 Foreman Packaging Automation <packaging@theforeman.org> - 4.0.1-1
- Update to 4.0.1

* Fri Oct 30 13:52:59 UTC 2026 Foreman Packaging Automation <packaging@theforeman.org> - 3.0.4-1
- Update to 3.0.4

* Wed Oct 14 04:28:49 UTC 2026 Foreman Packaging Automation <packaging@theforeman.org> - 3.0.3-1
- Update to 3.0.3

* Sun Aug 09 2026 Foreman Packaging Automation <packaging@theforeman.org> - 2.9.2-1
- Update to 2.9.2

* Thu Jul 30 2026 Odilon Sousa <osousa@redhat.com> - 2.8.4-2
- Bump release for EL10 rebuild

* Wed Jun 10 2026 Foreman Packaging Automation <packaging@theforeman.org> - 2.8.4-1
- Update to 2.8.4

* Wed Jan 21 2026 Foreman Packaging Automation <packaging@theforeman.org> - 2.8.3-1
- Update to 2.8.3

* Sun Jan 18 2026 Foreman Packaging Automation <packaging@theforeman.org> - 2.8.1-1
- Update to 2.8.1

* Wed Apr 30 2025 Foreman Packaging Automation <packaging@theforeman.org> - 2.7-1
- Update to 2.7

* Mon Mar 31 2025 Odilon Sousa <osousa@redhat.com> - 2.6-2
- Rebuild against python3.12

* Wed Sep 18 2024 Foreman Packaging Automation <packaging@theforeman.org> - 2.6-1
- Update to 2.6

* Tue Jan 16 2024 Odilon Sousa <osousa@redhat.com> - 2.3.1-7
- Remove SCL bits

* Tue Dec 12 2023 Patrick Creech <pcreech@redhat.com> - 2.3.1-6
- Rollback overzealous obsoletes

* Tue Nov 21 2023 Patrick Creech <pcreech@redhat.com> - 2.3.1-5
- Add python39 obsoletes to package

* Sat Nov 11 2023 Odilon Sousa <osousa@redhat.com> - 2.3.1-4
- Build against python 3.11

* Fri Apr 22 2022 Yanis Guenane <yguenane@redhat.com> - 2.3.1-3
- Build against python 3.9

* Tue Feb 22 2022 Odilon Sousa <osousa@redhat.com> - 2.3.1-2
- Release python-soupsieve 2.3.1

* Mon Feb 21 2022 Odilon Sousa <osousa@redhat.com> - 2.3.1-1
- Initial package.
