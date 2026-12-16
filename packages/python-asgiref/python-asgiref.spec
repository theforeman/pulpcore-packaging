%global python3_pkgversion 3.12
%global __python3 /usr/bin/python3.12

# Created by pyp2rpm-3.3.3
%global pypi_name asgiref

Name:           python%{python3_pkgversion}-%{pypi_name}
Version:        3.14.0
Release:        1%{?dist}
Summary:        ASGI specs, helper code, and adapters

License:        BSD
URL:            https://github.com/django/asgiref/
Source0:        https://files.pythonhosted.org/packages/source/a/%{pypi_name}/%{pypi_name}-%{version}.tar.gz
BuildArch:      noarch

BuildRequires:  python%{python3_pkgversion}-devel
BuildRequires:  python%{python3_pkgversion}-setuptools

%{?python_provide:%python_provide python%{python3_pkgversion}-%{pypi_name}}

%description
%{summary}


%prep
set -ex
%autosetup -n %{pypi_name}-%{version}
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
%{python3_sitelib}/%{pypi_name}
%{python3_sitelib}/%{pypi_name}-%{version}-py%{python3_version}.egg-info


%changelog
* Wed Dec 16 04:17:20 UTC 2026 Foreman Packaging Automation <packaging@theforeman.org> - 3.14.0-1
- Update to 3.14.0

* Fri Oct 30 13:52:05 UTC 2026 Foreman Packaging Automation <packaging@theforeman.org> - 3.13.0-1
- Update to 3.13.0

* Sun Aug 09 2026 Foreman Packaging Automation <packaging@theforeman.org> - 3.12.1-1
- Update to 3.12.1

* Tue Jul 28 2026 Odilon Sousa <osousa@redhat.com> - 3.11.1-2
- Bump release for EL10 rebuild

* Mon Mar 30 2026 Foreman Packaging Automation <packaging@theforeman.org> - 3.11.1-1
- Update to 3.11.1

* Wed Oct 22 2025 Foreman Packaging Automation <packaging@theforeman.org> - 3.10.0-1
- Update to 3.10.0

* Wed Jul 09 2025 Foreman Packaging Automation <packaging@theforeman.org> - 3.9.1-1
- Update to 3.9.1

* Mon Mar 31 2025 Odilon Sousa <osousa@redhat.com> - 3.8.1-2
- Rebuil against python3.12

* Wed Sep 11 2024 Foreman Packaging Automation <packaging@theforeman.org> - 3.8.1-1
- Update to 3.8.1

* Tue Jan 16 2024 Odilon Sousa <osousa@redhat.com> - 3.6.0-5
- Remove SCL bits

* Tue Dec 12 2023 Patrick Creech <pcreech@redhat.com> - 3.6.0-4
- Rollback overzealous obsoletes

* Tue Nov 21 2023 Patrick Creech <pcreech@redhat.com> - 3.6.0-3
- Add python39 obsoletes to package

* Sat Nov 11 2023 Odilon Sousa <osousa@redhat.com> - 3.6.0-2
- Build against python 3.11

* Fri Feb 03 2023 Odilon Sousa 3.6.0-1
- Update to 3.6.0

* Tue Sep 20 2022 Odilon Sousa 3.5.2-1
- Update to 3.5.2

* Tue Apr 26 2022 Yanis Guenane - 3.5.0-2
- Build against Python 3.9

* Fri Feb 04 2022 Odilon Sousa <osousa@redhat.com> - 3.5.0-1
- Release python-asgiref 3.5.0

* Wed Sep 08 2021 Evgeni Golov - 3.4.1-1
- Initial package.
