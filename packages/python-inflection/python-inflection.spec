%global python3_pkgversion 3.12
%global __python3 /usr/bin/python3.12

# Created by pyp2rpm-3.3.3
%global pypi_name inflection

Name:           python%{python3_pkgversion}-%{pypi_name}
Version:        0.6.1
Release:        1%{?dist}
Summary:        A port of Ruby on Rails inflector to Python

License:        MIT
URL:            https://github.com/jpvanhal/inflection
Source0:        https://files.pythonhosted.org/packages/source/i/%{pypi_name}/%{pypi_name}-%{version}.tar.gz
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
* Wed Dec  9 04:23:00 UTC 2026 Foreman Packaging Automation <packaging@theforeman.org> - 0.6.1-1
- Update to 0.6.1

* Wed Jul 29 2026 Odilon Sousa <osousa@redhat.com> - 0.5.1-9
- Bump release for EL10 rebuild

* Wed Apr 02 2025 Odilon Sousa <osousa@redhat.com> - 0.5.1-8
- Rebuild against python3.12

* Tue Jan 16 2024 Odilon Sousa <osousa@redhat.com> - 0.5.1-7
- Remove SCL bits

* Tue Dec 12 2023 Patrick Creech <pcreech@redhat.com> - 0.5.1-6
- Rollback overzealous obsoletes

* Tue Nov 21 2023 Patrick Creech <pcreech@redhat.com> - 0.5.1-5
- Add python39 obsoletes to package

* Sat Nov 11 2023 Odilon Sousa <osousa@redhat.com> - 0.5.1-4
- Build against python 3.11

* Fri Apr 22 2022 Yanis Guenane <yguenane@redhat.com> - 0.5.1-3
- Build against python 3.9

* Mon Sep 06 2021 Evgeni Golov - 0.5.1-2
- Build against Python 3.8

* Tue Aug 25 2020 Evgeni Golov 0.5.1-1
- Update to 0.5.1

* Thu Jun 18 2020 Evgeni Golov 0.5.0-1
- Update to 0.5.0

* Tue Apr 14 2020 Evgeni Golov 0.4.0-1
- Update to 0.4.0

* Fri Feb 28 2020 Zach Huntington-Meath <zhunting@redhat.com> - 0.3.1-2
- Bump release to build for el8

* Mon Nov 18 2019 Evgeni Golov - 0.3.1-1
- Initial package.
