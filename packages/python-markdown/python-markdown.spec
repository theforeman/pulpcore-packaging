%global python3_pkgversion 3.12
%global __python3 /usr/bin/python3.12

# Created by pyp2rpm-3.3.3
%global pypi_name Markdown
%global srcname markdown

Name:           python%{python3_pkgversion}-%{srcname}
Version:        3.11.4
Release:        1%{?dist}
Summary:        Python implementation of Markdown

License:        BSD License
URL:            https://Python-Markdown.github.io/
Source0:        https://files.pythonhosted.org/packages/source/m/%{srcname}/%{srcname}-%{version}.tar.gz
BuildArch:      noarch

BuildRequires:  python%{python3_pkgversion}-devel
BuildRequires:  python%{python3_pkgversion}-pip
BuildRequires:  python%{python3_pkgversion}-setuptools
BuildRequires:  python%{python3_pkgversion}-wheel
BuildRequires:  pyproject-rpm-macros

%{?python_provide:%python_provide python%{python3_pkgversion}-%{srcname}}

Obsoletes:      python3.11-%{srcname} < %{version}-%{release}

%description
%{summary}


%prep
set -ex
%autosetup -n %{srcname}-%{version}
# Use the EL-provided setuptools instead of the unavailable upstream minimum.
sed -i 's/"setuptools>=77.0"/"setuptools"/' pyproject.toml
sed -i 's/^license = "\(.*\)"/license = {text = "\1"}/' pyproject.toml
sed -i '/^license-files/d' pyproject.toml


%generate_buildrequires
%pyproject_buildrequires

%build
set -ex
%pyproject_wheel


%install
set -ex
%pyproject_install

%files -n python%{python3_pkgversion}-%{srcname}
%{python3_sitelib}/%{srcname}
%exclude %{_bindir}/markdown_py
%{python3_sitelib}/%{pypi_name}-%{version}.dist-info/


%changelog
* Mon Dec 14 2026 Odilon Sousa <osousa@redhat.com> - 3.11.4-1
- Add generated BuildRequires because EL9 AppStream pyproject macros do not require python3.12-packaging
- Use EL-provided setuptools by relaxing the upstream build-system requirement

* Sun Dec 13 04:21:01 UTC 2026 Foreman Packaging Automation <packaging@theforeman.org> - 3.11.4-1
- Update to 3.11.4

* Thu Nov  5 21:20:01 UTC 2026 Foreman Packaging Automation <packaging@theforeman.org> - 3.11.3-1
- Update to 3.11.3

* Fri Oct 30 13:52:17 UTC 2026 Foreman Packaging Automation <packaging@theforeman.org> - 3.11.2-1
- Update to 3.11.2

* Wed Oct 14 04:28:44 UTC 2026 Foreman Packaging Automation <packaging@theforeman.org> - 3.11.1-1
- Update to 3.11.1

* Sun Aug 30 04:26:29 UTC 2026 Foreman Packaging Automation <packaging@theforeman.org> - 3.10.3-1
- Update to 3.10.3

* Wed Jul 29 2026 Odilon Sousa <osousa@redhat.com> - 3.8.2-2
- Bump release for EL10 rebuild

* Wed Jul 09 2025 Foreman Packaging Automation <packaging@theforeman.org> - 3.8.2-1
- Update to 3.8.2
- Fix PEP 639 license format in pyproject.toml

* Tue Apr 08 2025 Odilon Sousa <osousa@redhat.com> - 3.7-3
- Add obsoletes for python3.11 package

* Tue Apr 01 2025 Odilon Sousa <osousa@redhat.com> - 3.7-2
- Rebuild against python3.12

* Wed Sep 18 2024 Foreman Packaging Automation <packaging@theforeman.org> - 3.7-1
- Update to 3.7

* Tue Jan 16 2024 Odilon Sousa <osousa@redhat.com> - 3.4.1-4
- Remove SCL bits

* Tue Nov 21 2023 Patrick Creech <pcreech@redhat.com> - 3.4.1-3
- Add python39 obsoletes to package

* Sat Nov 11 2023 Odilon Sousa <osousa@redhat.com> - 3.4.1-2
- Build against python 3.11

* Fri Feb 03 2023 Odilon Sousa 3.4.1-1
- Update to 3.4.1

* Fri Apr 22 2022 Yanis Guenane <yguenane@redhat.com> - 3.3.6-3
- Build against python 3.9

* Wed Feb 23 2022 Odilon Sousa <osousa@redhat.com> - 3.3.6-2
- Update dependencies

* Thu Feb 03 2022 Odilon Sousa <osousa@redhat.com> - 3.3.6-1
- Release python-markdown 3.3.6

* Fri Nov 05 2021 Satoe Imaishi - 3.3.4-4
- Don't obsolete python 3.6 package and exclude files in bin

* Wed Sep 29 2021 Evgeni Golov - 3.3.4-3
- Obsolete the old Python 3.6 package for smooth upgrade

* Wed Sep 08 2021 Evgeni Golov - 3.3.4-2
- Build against Python 3.8

* Fri Mar 19 2021 Evgeni Golov 3.3.4-1
- Update to 3.3.4

* Thu Oct 29 2020 Evgeni Golov 3.3.3-1
- Update to 3.3.3

* Tue Jun 23 2020 Evgeni Golov - 3.2.2-1
- Initial package.
