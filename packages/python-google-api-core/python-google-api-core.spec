%global python3_pkgversion 3.12
%global __python3 /usr/bin/python3.12

# Created by pyp2rpm-3.3.10
%global pypi_name google-api-core

Name:           python%{python3_pkgversion}-%{pypi_name}
Version:        2.46.2
Release:        1%{?dist}
Summary:        Google API client core library

License:        Apache 2.0
URL:            https://github.com/googleapis/python-api-core
Source0:        https://files.pythonhosted.org/packages/source/g/%{pypi_name}/google_api_core-%{version}.tar.gz
BuildArch:      noarch

BuildRequires:  python%{python3_pkgversion}-devel
BuildRequires:  python%{python3_pkgversion}-setuptools


Conflicts:      python%{python3_pkgversion}-protobuf = 3.20
Conflicts:      python%{python3_pkgversion}-protobuf = 3.20.1
Conflicts:      python%{python3_pkgversion}-protobuf = 4.21
Conflicts:      python%{python3_pkgversion}-protobuf = 4.21.1
Conflicts:      python%{python3_pkgversion}-protobuf = 4.21.2
Conflicts:      python%{python3_pkgversion}-protobuf = 4.21.3
Conflicts:      python%{python3_pkgversion}-protobuf = 4.21.4
Conflicts:      python%{python3_pkgversion}-protobuf = 4.21.5
Requires:       python%{python3_pkgversion}-google-auth >= 2.14.1
Requires:       python%{python3_pkgversion}-google-auth < 3.0.0
Requires:       python%{python3_pkgversion}-googleapis-common-protos >= 1.69.2
Requires:       python%{python3_pkgversion}-googleapis-common-protos < 2.0.0
Requires:       python%{python3_pkgversion}-opentelemetry-api >= 1.44.0
Requires:       python%{python3_pkgversion}-opentelemetry-api < 2.0.0
Requires:       python%{python3_pkgversion}-proto-plus >= 1.26.1
Requires:       python%{python3_pkgversion}-proto-plus < 2.0.0
Requires:       python%{python3_pkgversion}-protobuf >= 6.33.5
Requires:       python%{python3_pkgversion}-protobuf < 8.0.0
Requires:       python%{python3_pkgversion}-requests >= 2.33.0
Requires:       python%{python3_pkgversion}-requests < 3.0.0

%{?python_provide:%python_provide python%{python3_pkgversion}-%{pypi_name}}

%description
%{summary}


%prep
set -ex
%autosetup -n google_api_core-%{version}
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
%{python3_sitelib}/google
%{python3_sitelib}/google_api_core-%{version}-py%{python3_version}.egg-info


%changelog
* Wed Dec 16 04:17:05 UTC 2026 Foreman Packaging Automation <packaging@theforeman.org> - 2.46.2-1
- Update to 2.46.2

* Sun Dec 13 04:21:22 UTC 2026 Foreman Packaging Automation <packaging@theforeman.org> - 2.46.1-1
- Update to 2.46.1

* Thu Nov  5 21:20:02 UTC 2026 Foreman Packaging Automation <packaging@theforeman.org> - 2.44.0-1
- Update to 2.44.0

* Fri Oct 30 13:52:18 UTC 2026 Foreman Packaging Automation <packaging@theforeman.org> - 2.43.2-1
- Update to 2.43.2

* Wed Oct 14 04:29:01 UTC 2026 Foreman Packaging Automation <packaging@theforeman.org> - 2.42.0-1
- Update to 2.42.0

* Fri Sep 18 14:13:25 UTC 2026 Foreman Packaging Automation <packaging@theforeman.org> - 2.38.0-1
- Update to 2.38.0

* Tue Aug 11 2026 Foreman Packaging Automation <packaging@theforeman.org> - 2.34.0-1
- Update to 2.34.0
- Bump stale protobuf, googleapis-common-protos, and proto-plus Requires floors to match upstream 2.34.0

* Thu Jul 30 2026 Odilon Sousa <osousa@redhat.com> - 2.31.0-2
- Bump release for EL10 rebuild

* Wed Jun 10 2026 Foreman Packaging Automation <packaging@theforeman.org> - 2.31.0-1
- Update to 2.31.0
- Update googleapis-common-protos to >= 1.63.2, proto-plus to >= 1.24.0, protobuf to >= 5.29.6, requests to >= 2.33.0

* Fri Apr 17 2026 Odilon Sousa <osousa@redhat.com> - 2.30.3-2
- Fix protobuf bounds: >= 3.19.5,< 6 -> >= 4.25.8,< 8 (upstream 2.30.3 requires protobuf<8,>=4.25.8)

* Wed Apr 15 2026 Foreman Packaging Automation <packaging@theforeman.org> - 2.30.3-1
- Update to 2.30.3

* Sun Apr 05 2026 Foreman Packaging Automation <packaging@theforeman.org> - 2.30.2-1
- Update to 2.30.2

* Wed Apr 01 2026 Foreman Packaging Automation <packaging@theforeman.org> - 2.30.1-1
- Update to 2.30.1

* Mon Mar 30 2026 Foreman Packaging Automation <packaging@theforeman.org> - 2.30.0-1
- Update to 2.30.0

* Sun Jun 15 2025 Foreman Packaging Automation <packaging@theforeman.org> - 2.25.1-1
- Update to 2.25.1

* Wed Jun 04 2025 Foreman Packaging Automation <packaging@theforeman.org> - 2.25.0-1
- Update to 2.25.0

* Sun Apr 27 2025 Foreman Packaging Automation <packaging@theforeman.org> - 2.24.2-1
- Update to 2.24.2

* Tue Apr 08 2025 Odilon Sousa <osousa@redhat.com> - 2.24.1-2
- Rebuild against python3.12

* Wed Jan 29 2025 Foreman Packaging Automation <packaging@theforeman.org> - 2.24.1-1
- Update to 2.24.1

* Wed Dec 11 2024 Foreman Packaging Automation <packaging@theforeman.org> - 2.24.0-1
- Update to 2.24.0

* Wed Nov 13 2024 Foreman Packaging Automation <packaging@theforeman.org> - 2.23.0-1
- Update to 2.23.0

* Wed Oct 30 2024 Foreman Packaging Automation <packaging@theforeman.org> - 2.22.0-1
- Update to 2.22.0

* Mon Oct 21 2024 Foreman Packaging Automation <packaging@theforeman.org> - 2.21.0-1
- Update to 2.21.0

* Mon Sep 23 2024 Dieter Maes <dmaes@inuits.eu> - 2.20.0-1
- Initial package.
