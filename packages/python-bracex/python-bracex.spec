%global python3_pkgversion 3.12
%global __python3 /usr/bin/python3.12

# Created by pyp2rpm-3.3.3
%global pypi_name bracex

Name:           python%{python3_pkgversion}-%{pypi_name}
Version:        3.4
Release:        1%{?dist}
Summary:        Bash style brace expander

License:        MIT License
URL:            https://github.com/facelessuser/bracex
Source0:        https://files.pythonhosted.org/packages/source/b/%{pypi_name}/%{pypi_name}-%{version}.tar.gz
BuildArch:      noarch

BuildRequires:  python%{python3_pkgversion}-devel
BuildRequires:  python%{python3_pkgversion}-pip
BuildRequires:  python%{python3_pkgversion}-hatchling >= 0.21.1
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
* Wed Dec 23 04:18:31 UTC 2026 Foreman Packaging Automation <packaging@theforeman.org> - 3.4-1
- Update to 3.4

* Wed Dec 16 04:17:08 UTC 2026 Foreman Packaging Automation <packaging@theforeman.org> - 3.3-1
- Update to 3.3

* Sun Dec 13 04:21:01 UTC 2026 Foreman Packaging Automation <packaging@theforeman.org> - 3.2.4-1
- Update to 3.2.4

* Mon Nov  9 11:45:58 UTC 2026 Foreman Packaging Automation <packaging@theforeman.org> - 3.2.2-1
- Update to 3.2.2

* Thu Nov  5 21:19:57 UTC 2026 Foreman Packaging Automation <packaging@theforeman.org> - 3.2.1-1
- Update to 3.2.1

* Fri Oct 30 13:52:09 UTC 2026 Foreman Packaging Automation <packaging@theforeman.org> - 3.2-1
- Update to 3.2

* Wed Oct 14 04:29:03 UTC 2026 Foreman Packaging Automation <packaging@theforeman.org> - 3.1-1
- Update to 3.1

* Tue Aug 11 2026 Foreman Packaging Automation <packaging@theforeman.org> - 3.0.1-1
- Update to 3.0.1

* Tue Jul 28 2026 Odilon Sousa <osousa@redhat.com> - 3.0-2
- Bump release for EL10 rebuild

* Wed Jul 08 2026 Foreman Packaging Automation <packaging@theforeman.org> - 3.0-1
- Update to 3.0

* Wed Jul 09 2025 Foreman Packaging Automation <packaging@theforeman.org> - 2.6-1
- Update to 2.6

* Wed Mar 26 2025 Odilon Sousa <osousa@redhat.com> - 2.5-2
- Rebuild against python3.12

* Mon Sep 16 2024 Foreman Packaging Automation <packaging@theforeman.org> - 2.5-1
- Update to 2.5

* Tue Jan 16 2024 Odilon Sousa <osousa@redhat.com> - 2.2.1-6
- Remove SCL bits

* Tue Dec 12 2023 Patrick Creech <pcreech@redhat.com> - 2.2.1-5
- Rollback overzealous obsoletes

* Tue Nov 21 2023 Patrick Creech <pcreech@redhat.com> - 2.2.1-4
- Add python39 obsoletes to package

* Sat Nov 11 2023 Odilon Sousa <osousa@redhat.com> - 2.2.1-3
- Build against python 3.11

* Fri Apr 22 2022 Yanis Guenane <yguenane@redhat.com> - 2.2.1-2
- Build against python 3.9

* Thu Feb 03 2022 Odilon Sousa 2.2.1-1
- Update to 2.2.1

* Wed Nov 03 2021 Odilon Sousa 2.2-1
- Update to 2.2

* Mon Sep 06 2021 Evgeni Golov - 2.1.1-2
- Build against Python 3.8

* Wed Mar 31 2021 Evgeni Golov - 2.1.1-1
- Initial package.
