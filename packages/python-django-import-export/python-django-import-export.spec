%global python3_pkgversion 3.12
%global __python3 /usr/bin/python3.12
%{?python_disable_dependency_generator}

# Created by pyp2rpm-3.3.3
%global pypi_name django-import-export
%global src_name django_import_export

Name:           python%{python3_pkgversion}-%{pypi_name}
Version:        4.4.8
Release:        1%{?dist}
Summary:        Django application and library for importing and exporting data with included admin integration

License:        BSD License
URL:            https://github.com/django-import-export/django-import-export
Source0:        https://files.pythonhosted.org/packages/source/d/%{src_name}/%{src_name}-%{version}.tar.gz
BuildArch:      noarch

BuildRequires:  python%{python3_pkgversion}-devel
BuildRequires:  python%{python3_pkgversion}-pip
BuildRequires:  python%{python3_pkgversion}-setuptools
BuildRequires:  python%{python3_pkgversion}-setuptools-scm
BuildRequires:  python%{python3_pkgversion}-wheel
BuildRequires:  pyproject-rpm-macros

Requires:       python%{python3_pkgversion}-diff-match-patch == 20241021
Requires:       python%{python3_pkgversion}-django >= 4.2
Requires:       python%{python3_pkgversion}-tablib >= 3.7.0

%{?python_provide:%python_provide python%{python3_pkgversion}-%{pypi_name}}

Obsoletes:      python3.11-%{pypi_name} < %{version}-%{release}

%description
%{summary}



%prep
set -ex
%autosetup -n %{src_name}-%{version}
# Remove bundled egg-info
rm -rf %{src_name}.egg-info


%build
set -ex
%pyproject_wheel


%install
set -ex
%pyproject_install


%files -n python%{python3_pkgversion}-%{pypi_name}
%license LICENSE
%doc README.rst
%{python3_sitelib}/import_export
%{python3_sitelib}/django_import_export-%{version}.dist-info/


%changelog
* Wed Dec 23 04:18:32 UTC 2026 Foreman Packaging Automation <packaging@theforeman.org> - 4.4.8-1
- Update to 4.4.8

* Sun Dec 13 04:21:37 UTC 2026 Foreman Packaging Automation <packaging@theforeman.org> - 4.4.7-1
- Update to 4.4.7

* Tue Nov 10 11:39:38 UTC 2026 Foreman Packaging Automation <packaging@theforeman.org> - 4.4.5-1
- Update to 4.4.5

* Fri Oct 30 13:52:41 UTC 2026 Foreman Packaging Automation <packaging@theforeman.org> - 4.4.4-1
- Update to 4.4.4

* Thu Oct 22 15:49:43 UTC 2026 Foreman Packaging Automation <packaging@theforeman.org> - 4.4.3-1
- Update to 4.4.3

* Sun Oct 18 04:26:10 UTC 2026 Foreman Packaging Automation <packaging@theforeman.org> - 4.4.2-1
- Update to 4.4.2

* Tue Jul 28 2026 Odilon Sousa <osousa@redhat.com> - 4.4.1-2
- Bump release for EL10 rebuild

* Wed May 06 2026 Foreman Packaging Automation <packaging@theforeman.org> - 4.4.1-1
- Update to 4.4.1

* Sun Mar 22 2026 Foreman Packaging Automation <packaging@theforeman.org> - 4.4.0-1
- Update to 4.4.0
- Switch to pyproject build (setup.py removed upstream)

* Mon Apr 07 2025 Odilon Sousa <osousa@redhat.com> - 3.3.9-3
- Add obsoletes for python3.11 package

* Thu Mar 27 2025 Odilon Sousa <osousa@redhat.com> - 3.3.9-2
- Rebuild against python3.12

* Wed Sep 18 2024 Foreman Packaging Automation <packaging@theforeman.org> - 3.3.9-1
- Update to 3.3.9

* Tue Jan 16 2024 Odilon Sousa <osousa@redhat.com> - 3.1.0-4
- Remove SCL bits

* Fri Nov 17 2023 Odilon Sousa <osousa@redhat.com> - 3.1.0-3
- Obsolete python39 packages for a smooth upgrade

* Sat Nov 11 2023 Odilon Sousa <osousa@redhat.com> - 3.1.0-2
- Build against python 3.11

* Mon Oct 02 2023 Odilon Sousa <osousa@redhat.com> - 3.1.0-1
- Release python-django-import-export 3.1.0

* Fri Feb 03 2023 Odilon Sousa 3.0.2-1
- Update to 3.0.2

* Tue Sep 20 2022 Odilon Sousa 2.8.0-1
- Update to 2.8.0

* Tue May 10 2022 Yanis Guenane <yguenane@redhat.com> - 2.7.1-6
- Obsolete the old Python 3.8 package for smooth upgrade

* Fri May 06 2022 Odilon Sousa <osousa@redhat.com> - 2.7.1-5
- Rebuilding with python_disable_dependency_generator macro

* Fri Apr 22 2022 Yanis Guenane <yguenane@redhat.com> - 2.7.1-4
- Build against python 3.9

* Thu Mar 03 2022 Odilon Sousa <osousa@redhat.com> - 2.7.1-3
- Add obsolete again for smooth upgrade 

* Mon Feb 14 2022 Patrick Creech <pcreech@redhat.com> - 2.7.1-2
- fixup dependency issues

* Mon Feb 07 2022 Odilon Sousa 2.7.1-1
- Update to 2.7.1

* Mon Nov 15 2021 Odilon Sousa <osousa@redhat.com> - 2.6.1-1
- Release python-django-import-export 2.6.1

* Tue Oct 19 2021 Evgeni Golov - 2.5.0-3
- Obsolete the old Python 3.6 package for smooth upgrade

* Mon Sep 06 2021 Evgeni Golov - 2.5.0-2
- Build against Python 3.8

* Fri Mar 19 2021 Evgeni Golov 2.5.0-1
- Update to 2.5.0

* Mon Nov 02 2020 Evgeni Golov 2.4.0-1
- Update to 2.4.0

* Tue Aug 25 2020 Evgeni Golov 2.3.0-1
- Update to 2.3.0

* Tue Apr 28 2020 Evgeni Golov - 2.0.2-1
- Initial package.
