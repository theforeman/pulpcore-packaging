%global python3_pkgversion 3.12
%global __python3 /usr/bin/python3.12

# Created by pyp2rpm-3.3.10
%global pypi_name google-cloud-storage

Name:           python%{python3_pkgversion}-%{pypi_name}
Version:        3.18.2
Release:        1%{?dist}
Summary:        Google Cloud Storage API client library

License:        Apache 2.0
URL:            https://github.com/googleapis/python-storage
Source0:        https://files.pythonhosted.org/packages/source/g/%{pypi_name}/google_cloud_storage-%{version}.tar.gz
BuildArch:      noarch

BuildRequires:  python%{python3_pkgversion}-devel
BuildRequires:  python%{python3_pkgversion}-setuptools
BuildRequires:  python%{python3_pkgversion}-pip
BuildRequires:  python%{python3_pkgversion}-wheel
BuildRequires:  pyproject-rpm-macros

Requires:       python%{python3_pkgversion}-google-api-core >= 2.27.0
Requires:       python%{python3_pkgversion}-google-api-core < 3.0.0
Requires:       python%{python3_pkgversion}-google-auth >= 2.26.1
Requires:       python%{python3_pkgversion}-google-auth < 3.0.0
Requires:       python%{python3_pkgversion}-google-cloud-core >= 2.4.2
Requires:       python%{python3_pkgversion}-google-cloud-core < 3.0.0
Requires:       python%{python3_pkgversion}-google-crc32c >= 1.6.0
Requires:       python%{python3_pkgversion}-google-crc32c < 2.0.0
Requires:       python%{python3_pkgversion}-google-resumable-media >= 2.7.2
Requires:       python%{python3_pkgversion}-google-resumable-media < 3.0.0
Requires:       python%{python3_pkgversion}-requests >= 2.22.0
Requires:       python%{python3_pkgversion}-requests < 3.0.0

%{?python_provide:%python_provide python%{python3_pkgversion}-%{pypi_name}}

%description
%{summary}

%prep
set -ex
%autosetup -n google_cloud_storage-%{version}
# Remove bundled egg-info
rm -rf %{pypi_name}.egg-info



%generate_buildrequires
%pyproject_buildrequires

%build
set -ex
%pyproject_wheel



%install
set -ex
%pyproject_install



%files -n python%{python3_pkgversion}-%{pypi_name}
%{python3_sitelib}/google
%{python3_sitelib}/google_cloud_storage-%{version}.dist-info/


%changelog
* Wed Dec 23 04:18:30 UTC 2026 Foreman Packaging Automation <packaging@theforeman.org> - 3.18.2-1
- Update to 3.18.2

* Mon Dec 14 2026 Odilon Sousa <osousa@redhat.com> - 3.18.1-2
- Fix duplicate changelog entry from package update

* Sun Dec 13 04:21:05 UTC 2026 Foreman Packaging Automation <packaging@theforeman.org> - 3.18.1-1
- Update to 3.18.1

* Sun Oct 18 04:26:18 UTC 2026 Foreman Packaging Automation <packaging@theforeman.org> - 3.17.1-1
- Update to 3.17.1

* Wed Oct 14 04:28:52 UTC 2026 Foreman Packaging Automation <packaging@theforeman.org> - 3.17.0-1
- Update to 3.17.0

* Wed Sep  9 04:27:50 UTC 2026 Foreman Packaging Automation <packaging@theforeman.org> - 3.14.1-1
- Update to 3.14.1

* Sun Aug 09 2026 Foreman Packaging Automation <packaging@theforeman.org> - 3.13.1-1
- Update to 3.13.1

* Thu Jul 30 2026 Odilon Sousa <osousa@redhat.com> - 3.12.0-2
- Bump release for EL10 rebuild

* Sun Jun 28 2026 Foreman Packaging Automation <packaging@theforeman.org> - 3.12.0-1
- Update to 3.12.0

* Wed Jun 10 2026 Foreman Packaging Automation <packaging@theforeman.org> - 3.11.0-1
- Update to 3.11.0
- Update google-api-core minimum to >= 2.27.0, google-crc32c minimum to >= 1.6.0

* Sun Apr 05 2026 Foreman Packaging Automation <packaging@theforeman.org> - 3.10.1-1
- Update to 3.10.1

* Wed Jul 09 2025 Foreman Packaging Automation <packaging@theforeman.org> - 3.2.0-1
- Update to 3.2.0

* Sun Jun 22 2025 Foreman Packaging Automation <packaging@theforeman.org> - 3.1.1-1
- Update to 3.1.1

* Tue Apr 08 2025 Odilon Sousa <osousa@redhat.com> - 3.1.0-2
- Rebuild against python3.12

* Wed Mar 05 2025 Foreman Packaging Automation <packaging@theforeman.org> - 3.1.0-1
- Update to 3.1.0

* Wed Feb 05 2025 Foreman Packaging Automation <packaging@theforeman.org> - 3.0.0-1
- Update to 3.0.0

* Wed Dec 11 2024 Foreman Packaging Automation <packaging@theforeman.org> - 2.19.0-1
- Update to 2.19.0

* Mon Sep 23 2024 Dieter Maes <dmaes@inuits.eu>  - 2.18.2-1
- Initial package.
