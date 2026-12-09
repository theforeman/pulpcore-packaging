%global python3_pkgversion 3.12
%global __python3 /usr/bin/python3.12

# Created by pyp2rpm-3.3.3
%global pypi_name humanfriendly

Name:           python%{python3_pkgversion}-%{pypi_name}
Version:        10.1
Release:        1%{?dist}
Summary:        Human friendly output for text interfaces using Python

License:        MIT
URL:            https://humanfriendly.readthedocs.io
Source0:        https://files.pythonhosted.org/packages/source/h/%{pypi_name}/%{pypi_name}-%{version}.tar.gz
BuildArch:      noarch

BuildRequires:  python%{python3_pkgversion}-devel
BuildRequires:  python%{python3_pkgversion}-setuptools

%{?python_provide:%python_provide python%{python3_pkgversion}-%{pypi_name}}

Obsoletes:      python3.11-%{pypi_name} < %{version}-%{release}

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
%license LICENSE.txt
%doc docs/readme.rst README.rst
%exclude %{_bindir}/humanfriendly
%{python3_sitelib}/%{pypi_name}
%{python3_sitelib}/%{pypi_name}-%{version}-py%{python3_version}.egg-info


%changelog
* Wed Dec  9 04:23:03 UTC 2026 Foreman Packaging Automation <packaging@theforeman.org> - 10.1-1
- Update to 10.1

* Wed Jul 29 2026 Odilon Sousa <osousa@redhat.com> - 10.0-10
- Bump release for EL10 rebuild

* Tue Apr 08 2025 Odilon Sousa <osousa@redhat.com> - 10.0-9
- Add obsoletes for python3.11 package

* Tue Apr 01 2025 Odilon Sousa <osousa@redhat.com> - 10.0-8
- Rebuild python-humanfriendly against python3.12

* Tue Jan 16 2024 Odilon Sousa <osousa@redhat.com> - 10.0-7
- Remove SCL bits

* Tue Nov 21 2023 Patrick Creech <pcreech@redhat.com> - 10.0-6
- Add python39 obsoletes to package

* Sat Nov 11 2023 Odilon Sousa <osousa@redhat.com> - 10.0-5
- Build against python 3.11

* Tue Jun 14 2022 Odilon Sousa <osousa@redhat.com> - 10.0-4
- Exclude files in bin for a better upgrade from python38 to python39 and
  removes Obsolete

* Mon May 23 2022 Odilon Sousa <osousa@redhat.com> - 10.0-3
- Obsolete the old Python 3.8 package for smooth upgrade

* Fri Apr 22 2022 Yanis Guenane <yguenane@redhat.com> - 10.0-2
- Build against python 3.9

* Mon Feb 07 2022 Odilon Sousa - 10.0-1
- Initial package.
