%global python3_pkgversion 3.12
%global __python3 /usr/bin/python3.12

# Disable debug
%define debug_package %{nil}

# Created by pyp2rpm-3.3.3
%global pypi_name pbs-installer
%global srcname pbs_installer

Name:           python%{python3_pkgversion}-%{srcname}
Version:        2026.12.15
Release:        1%{?dist}
Summary:        Installer for Python Build Standalone
BuildArch:      noarch

License:        MIT
URL:            https://github.com/frostming/pbs-installer
Source0:        https://files.pythonhosted.org/packages/source/p/%{srcname}/%{srcname}-%{version}.tar.gz

BuildRequires:  python%{python3_pkgversion}-devel
BuildRequires:  python%{python3_pkgversion}-pip
BuildRequires:  python%{python3_pkgversion}-pdm-backend
BuildRequires:  python%{python3_pkgversion}-wheel
BuildRequires:  pyproject-rpm-macros

%{?python_provide:%python_provide python%{python3_pkgversion}-%{srcname}}

%description
%{summary}


%package -n python%{python3_pkgversion}-%{srcname}+install
Summary: Metapackage for python%{python3_pkgversion}-%{srcname}: install extra
Requires: python%{python3_pkgversion}-zstandard >= 0.21.0

%description -n python%{python3_pkgversion}-%{srcname}+install
This is a metapackage bringing in install extra requires for python%{python3_pkgversion}-%{srcname}
It contains no code, just makes sure the dependencies are installed.

%files -n python%{python3_pkgversion}-%{srcname}+install
%ghost %{python3_sitelib}/%{srcname}-%{version}.dist-info/

%package -n python%{python3_pkgversion}-%{srcname}+download
Summary: Metapackage for python%{python3_pkgversion}-%{srcname}: download extra
Requires: python%{python3_pkgversion}-httpx >= 0.27.0
Requires: python%{python3_pkgversion}-httpx < 1

%description -n python%{python3_pkgversion}-%{srcname}+download
This is a metapackage bringing in install extra requires for python%{python3_pkgversion}-%{srcname}
It contains no code, just makes sure the dependencies are installed.

%files -n python%{python3_pkgversion}-%{srcname}+download
%ghost %{python3_sitelib}/%{srcname}-%{version}.dist-info/


%prep
set -ex
%autosetup -n %{srcname}-%{version}

%build
set -ex
%pyproject_wheel


%install
set -ex
%pyproject_install

%files -n python%{python3_pkgversion}-%{srcname}
%{python3_sitelib}/%{srcname}
%{python3_sitelib}/%{srcname}-%{version}.dist-info/
%exclude %{_bindir}/pbs-install


%changelog
* Wed Dec 16 04:17:14 UTC 2026 Foreman Packaging Automation <packaging@theforeman.org> - 2026.12.15-1
- Update to 2026.12.15

* Sun Dec 13 04:21:09 UTC 2026 Foreman Packaging Automation <packaging@theforeman.org> - 2026.12.11-1
- Update to 2026.12.11

* Fri Oct 30 13:52:16 UTC 2026 Foreman Packaging Automation <packaging@theforeman.org> - 2026.10.25-1
- Update to 2026.10.25

* Sun Oct 18 04:26:24 UTC 2026 Foreman Packaging Automation <packaging@theforeman.org> - 2026.10.13-1
- Update to 2026.10.13

* Wed Oct 14 04:28:43 UTC 2026 Foreman Packaging Automation <packaging@theforeman.org> - 2026.10.3-1
- Update to 2026.10.3

* Thu Sep  3 21:40:17 UTC 2026 Foreman Packaging Automation <packaging@theforeman.org> - 2026.9.1-1
- Update to 2026.9.1

* Thu Aug 27 11:20:32 UTC 2026 Foreman Packaging Automation <packaging@theforeman.org> - 2026.8.25-1
- Update to 2026.8.25

* Tue Aug 11 2026 Foreman Packaging Automation <packaging@theforeman.org> - 2026.8.7-1
- Update to 2026.8.7

* Mon Jul 27 2026 Odilon Sousa <osousa@redhat.com> - 2026.6.10-2
- Bump release for EL10 rebuild

* Sun Jun 28 2026 Foreman Packaging Automation <packaging@theforeman.org> - 2026.6.10-1
- Update to 2026.6.10

* Wed Jun 10 2026 Foreman Packaging Automation <packaging@theforeman.org> - 2026.6.2-1
- Update to 2026.6.2

* Wed May 27 2026 Foreman Packaging Automation <packaging@theforeman.org> - 2026.5.10-1
- Update to 2026.5.10

* Sun May 10 2026 Foreman Packaging Automation <packaging@theforeman.org> - 2026.5.8-1
- Update to 2026.5.8

* Wed May 06 2026 Foreman Packaging Automation <packaging@theforeman.org> - 2026.5.4-1
- Update to 2026.5.4

* Wed Apr 15 2026 Foreman Packaging Automation <packaging@theforeman.org> - 2026.4.7-1
- Update to 2026.4.7

* Mon Mar 30 2026 Foreman Packaging Automation <packaging@theforeman.org> - 2026.3.25-1
- Update to 2026.3.25

* Sun Mar 22 2026 Foreman Packaging Automation <packaging@theforeman.org> - 2026.3.20-1
- Update to 2026.3.20

* Wed Mar 18 2026 Foreman Packaging Automation <packaging@theforeman.org> - 2026.3.10-1
- Update to 2026.3.10

* Sun Mar 08 2026 Foreman Packaging Automation <packaging@theforeman.org> - 2026.3.3-1
- Update to 2026.3.3

* Sun Nov 30 2025 Foreman Packaging Automation <packaging@theforeman.org> - 2025.11.20-1
- Update to 2025.11.20

* Wed Nov 19 2025 Foreman Packaging Automation <packaging@theforeman.org> - 2025.10.31-1
- Update to 2025.10.31

* Wed Oct 22 2025 Foreman Packaging Automation <packaging@theforeman.org> - 2025.10.14-1
- Update to 2025.10.14

* Wed Mar 19 2025 Odilon Sousa <osousa@redhat.com> - 2025.2.12-2
- Rebuild against python3.12

* Mon Mar 10 2025 Odilon Sousa - 2025.2.12-1
- Initial package.
