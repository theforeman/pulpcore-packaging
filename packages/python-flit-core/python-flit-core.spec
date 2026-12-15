%global python3_pkgversion 3.12
%global __python3 /usr/bin/python3.12

%global pypi_name flit_core

Name:           python%{python3_pkgversion}-%{pypi_name}
Version:        4.2.0
Release:        2%{?dist}
Summary:        Distribution-building parts of Flit. See flit package for more information

# Check if the automatically generated License and its spelling is correct for Fedora
# https://docs.fedoraproject.org/en-US/packaging-guidelines/LicensingGuidelines/
License:        BSD
URL:            https://pypi.org/project/flit-core/
Source:         https://files.pythonhosted.org/packages/source/f/%{pypi_name}/%{pypi_name}-%{version}.tar.gz

BuildArch:      noarch
BuildRequires:  python%{python3_pkgversion}-devel
BuildRequires:  python%{python3_pkgversion}-tomli
BuildRequires:  pyproject-rpm-macros
BuildRequires:  python%{python3_pkgversion}-pip
BuildRequires:  python%{python3_pkgversion}-packaging

Requires:       pyproject-rpm-macros


Provides:       %{pypi_name} = %{version}
Provides:       flit-core = %{version}
%if 0%{?rhel} >= 10
Provides:       python3-flit-core = %{version}-%{release}
Obsoletes:      python3-flit-core < %{version}-%{release}
%else
Provides:       python%{python3_pkgversion}-flit-core = %{version}-%{release}
Obsoletes:      python%{python3_pkgversion}-flit-core < %{version}-%{release}
%endif
%{?python_provide:%python_provide python%{python3_pkgversion}-%{pypi_name}}

%description
%{summary}


%prep
set -ex
%autosetup -n %{pypi_name}-%{version}

%generate_buildrequires
%pyproject_buildrequires -R


%build
set -ex
%pyproject_wheel


%install
set -ex
%pyproject_install


%files -n python%{python3_pkgversion}-%{pypi_name}
%license LICENSE
%doc README.rst
%{python3_sitelib}/%{pypi_name}
%{python3_sitelib}/%{pypi_name}-%{version}.dist-info/

%changelog
* Tue Dec 15 2026 Odilon Sousa <osousa@redhat.com> - 4.2.0-2
- Provide hyphenated names and obsolete conflicting legacy RPMs
- Generate build requirements and add packaging for pyproject helper

* Fri Oct 30 13:52:31 UTC 2026 Foreman Packaging Automation <packaging@theforeman.org> - 4.2.0-1
- Update to 4.2.0

* Fri Sep 18 14:13:20 UTC 2026 Foreman Packaging Automation <packaging@theforeman.org> - 4.1.0-1
- Update to 4.1.0

* Sun Aug 09 2026 Foreman Packaging Automation <packaging@theforeman.org> - 4.0.2-1
- Update to 4.0.2

* Fri Jul 24 2026 Odilon Sousa <osousa@redhat.com> - 3.12.0-2
- Bump release for EL10 rebuild

* Wed Apr 30 2025 Foreman Packaging Automation <packaging@theforeman.org> - 3.12.0-1
- Update to 3.12.0

* Tue Mar 18 2025 Odilon Sousa <osousa@redhat.com> - 3.11.0-2
- Rebuild against python3.12

* Sun Feb 23 2025 Foreman Packaging Automation <packaging@theforeman.org> - 3.11.0-1
- Update to 3.11.0

* Sun Feb 16 2025 Foreman Packaging Automation <packaging@theforeman.org> - 3.10.1-1
- Update to 3.10.1

* Tue Jan 16 2024 Odilon Sousa <osousa@redhat.com> - 3.9.0-7
- Remove SCL bits

* Tue Dec 12 2023 Patrick Creech <pcreech@redhat.com> - 3.9.0-6
- Rollback overzealous obsoletes

* Tue Nov 21 2023 Patrick Creech <pcreech@redhat.com> - 3.9.0-5
- Add python39 obsoletes to package

* Sat Nov 11 2023 Odilon Sousa <osousa@redhat.com> - 3.9.0-4
- Build against python 3.11

* Fri Oct 13 2023 Odilon Sousa <osousa@redhat.com> - 3.9.0-3
- Add pyproject-rpm-macros to requirements

* Thu Jul 20 2023 Odilon Sousa <osousa@redhat.com> - 3.9.0-2
- Add package requirements

* Fri Jul 14 2023 dilon Sousa - 3.9.0-1
- Initial package.
