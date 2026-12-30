%global python3_pkgversion 3.12
%global __python3 /usr/bin/python3.12

# Created by pyp2rpm-3.3.3
%global pypi_name botocore

Name:           python%{python3_pkgversion}-%{pypi_name}
Version:        1.45.10
Release:        1%{?dist}
Summary:        Low-level, data-driven core of boto 3

License:        Apache License 2.0
URL:            https://github.com/boto/botocore
Source0:        https://files.pythonhosted.org/packages/source/b/%{pypi_name}/%{pypi_name}-%{version}.tar.gz
BuildArch:      noarch

BuildRequires:  python%{python3_pkgversion}-devel
BuildRequires:  python%{python3_pkgversion}-setuptools

# EL10's native Python 3.12 provider and EL9's system Python use epoch 1.
# Pulpcore's separate Python 3.12 build on EL9 remains epochless.
%if 0%{?rhel} == 10 || (0%{?rhel} == 9 && "%{?python3_pkgversion}" != "3.12")
Requires:       (python%{python3_pkgversion}-dateutil >= 1:2.1 with python%{python3_pkgversion}-dateutil < 1:3.0.0)
%else
Requires:       (python%{python3_pkgversion}-dateutil >= 2.1 with python%{python3_pkgversion}-dateutil < 3.0.0)
%endif
Requires:       python%{python3_pkgversion}-jmespath < 2.0.0
Requires:       python%{python3_pkgversion}-jmespath >= 0.7.1
Requires:       python%{python3_pkgversion}-urllib3 < 3
Conflicts:       python%{python3_pkgversion}-urllib3 = 2.2.0
Requires:       python%{python3_pkgversion}-urllib3 >= 1.25.4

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
%license LICENSE.txt tests/unit/auth/aws4_testsuite/LICENSE
%doc README.rst docs/README.md tests/unit/auth/aws4_testsuite/post-sts-token/readme.txt tests/unit/response_parsing/README.rst
%{python3_sitelib}/%{pypi_name}
%{python3_sitelib}/%{pypi_name}-%{version}-py%{python3_version}.egg-info


%changelog
* Wed Dec 30 04:18:55 UTC 2026 Foreman Packaging Automation <packaging@theforeman.org> - 1.45.10-1
- Update to 1.45.10

* Mon Dec 28 14:12:52 UTC 2026 Foreman Packaging Automation <packaging@theforeman.org> - 1.45.8-1
- Update to 1.45.8

* Thu Dec 24 2026 Jakub Duchek <jakduch@seznam.cz> - 1.45.1-2
- Use the native epoch-aware dateutil provider on EL10

* Wed Dec 16 04:17:11 UTC 2026 Foreman Packaging Automation <packaging@theforeman.org> - 1.45.1-1
- Update to 1.45.1

* Sun Dec 13 04:21:17 UTC 2026 Foreman Packaging Automation <packaging@theforeman.org> - 1.44.23-1
- Update to 1.44.23

* Wed Nov 11 04:19:54 UTC 2026 Foreman Packaging Automation <packaging@theforeman.org> - 1.44.0-1
- Update to 1.44.0

* Tue Nov 10 11:39:48 UTC 2026 Foreman Packaging Automation <packaging@theforeman.org> - 1.43.127-1
- Update to 1.43.127

* Mon Nov  9 11:45:57 UTC 2026 Foreman Packaging Automation <packaging@theforeman.org> - 1.43.126-1
- Update to 1.43.126

* Thu Nov  5 21:20:07 UTC 2026 Foreman Packaging Automation <packaging@theforeman.org> - 1.43.125-1
- Update to 1.43.125

* Fri Oct 30 20:36:30 UTC 2026 Foreman Packaging Automation <packaging@theforeman.org> - 1.43.123-1
- Update to 1.43.123

* Fri Oct 30 13:52:15 UTC 2026 Foreman Packaging Automation <packaging@theforeman.org> - 1.43.122-1
- Update to 1.43.122

* Sun Oct 18 04:26:05 UTC 2026 Foreman Packaging Automation <packaging@theforeman.org> - 1.43.114-1
- Update to 1.43.114

* Wed Oct 14 04:28:55 UTC 2026 Foreman Packaging Automation <packaging@theforeman.org> - 1.43.113-1
- Update to 1.43.113

* Sun Sep 20 04:27:37 UTC 2026 Foreman Packaging Automation <packaging@theforeman.org> - 1.43.98-1
- Update to 1.43.98

* Fri Sep 18 14:13:30 UTC 2026 Foreman Packaging Automation <packaging@theforeman.org> - 1.43.97-1
- Update to 1.43.97

* Sun Sep 13 04:28:05 UTC 2026 Foreman Packaging Automation <packaging@theforeman.org> - 1.43.93-1
- Update to 1.43.93

* Wed Sep  9 04:27:54 UTC 2026 Foreman Packaging Automation <packaging@theforeman.org> - 1.43.90-1
- Update to 1.43.90

* Sun Sep  6 04:26:17 UTC 2026 Foreman Packaging Automation <packaging@theforeman.org> - 1.43.89-1
- Update to 1.43.89

* Thu Sep  3 21:40:33 UTC 2026 Foreman Packaging Automation <packaging@theforeman.org> - 1.43.88-1
- Update to 1.43.88

* Sun Aug 30 04:26:26 UTC 2026 Foreman Packaging Automation <packaging@theforeman.org> - 1.43.83-1
- Update to 1.43.83

* Thu Aug 27 11:20:28 UTC 2026 Foreman Packaging Automation <packaging@theforeman.org> - 1.43.81-1
- Update to 1.43.81

* Tue Aug 11 2026 Foreman Packaging Automation <packaging@theforeman.org> - 1.43.68-1
- Update to 1.43.68

* Tue Jul 28 2026 Odilon Sousa <osousa@redhat.com> - 1.43.42-2
- Bump release for EL10 rebuild

* Wed Jul 08 2026 Foreman Packaging Automation <packaging@theforeman.org> - 1.43.42-1
- Update to 1.43.42

* Sun Jun 28 2026 Foreman Packaging Automation <packaging@theforeman.org> - 1.43.36-1
- Update to 1.43.36

* Wed Jun 10 2026 Foreman Packaging Automation <packaging@theforeman.org> - 1.43.26-1
- Update to 1.43.26

* Wed May 27 2026 Foreman Packaging Automation <packaging@theforeman.org> - 1.43.15-1
- Update to 1.43.15

* Sun May 10 2026 Foreman Packaging Automation <packaging@theforeman.org> - 1.43.6-1
- Update to 1.43.6

* Wed May 06 2026 Foreman Packaging Automation <packaging@theforeman.org> - 1.43.4-1
- Update to 1.43.4

* Sun Apr 26 2026 Foreman Packaging Automation <packaging@theforeman.org> - 1.42.96-1
- Update to 1.42.96

* Wed Apr 22 2026 Foreman Packaging Automation <packaging@theforeman.org> - 1.42.93-1
- Update to 1.42.93

* Wed Apr 15 2026 Foreman Packaging Automation <packaging@theforeman.org> - 1.42.89-1
- Update to 1.42.89

* Wed Apr 08 2026 Foreman Packaging Automation <packaging@theforeman.org> - 1.42.85-1
- Update to 1.42.85

* Sun Apr 05 2026 Foreman Packaging Automation <packaging@theforeman.org> - 1.42.83-1
- Update to 1.42.83

* Wed Apr 01 2026 Foreman Packaging Automation <packaging@theforeman.org> - 1.42.80-1
- Update to 1.42.80

* Mon Mar 30 2026 Foreman Packaging Automation <packaging@theforeman.org> - 1.42.79-1
- Update to 1.42.79

* Sun Mar 29 2026 Foreman Packaging Automation <packaging@theforeman.org> - 1.42.78-1
- Update to 1.42.78

* Sun Sep 14 2025 Foreman Packaging Automation <packaging@theforeman.org> - 1.40.30-1
- Update to 1.40.30

* Wed Aug 06 2025 Foreman Packaging Automation <packaging@theforeman.org> - 1.40.3-1
- Update to 1.40.3

* Sun Jul 27 2025 Foreman Packaging Automation <packaging@theforeman.org> - 1.39.14-1
- Update to 1.39.14

* Sun Jul 20 2025 Foreman Packaging Automation <packaging@theforeman.org> - 1.39.9-1
- Update to 1.39.9

* Wed Jul 16 2025 Foreman Packaging Automation <packaging@theforeman.org> - 1.39.6-1
- Update to 1.39.6

* Sun Jul 13 2025 Foreman Packaging Automation <packaging@theforeman.org> - 1.39.4-1
- Update to 1.39.4

* Wed Jul 09 2025 Foreman Packaging Automation <packaging@theforeman.org> - 1.39.3-1
- Update to 1.39.3

* Wed Jul 02 2025 Foreman Packaging Automation <packaging@theforeman.org> - 1.39.1-1
- Update to 1.39.1

* Sun Jun 29 2025 Foreman Packaging Automation <packaging@theforeman.org> - 1.38.46-1
- Update to 1.38.46

* Sun Jun 22 2025 Foreman Packaging Automation <packaging@theforeman.org> - 1.38.41-1
- Update to 1.38.41

* Wed Jun 18 2025 Foreman Packaging Automation <packaging@theforeman.org> - 1.38.38-1
- Update to 1.38.38

* Fri Jun 13 2025 Foreman Packaging Automation <packaging@theforeman.org> - 1.38.36-1
- Update to 1.38.36

* Sun Jun 08 2025 Foreman Packaging Automation <packaging@theforeman.org> - 1.38.32-1
- Update to 1.38.32

* Sun Jun 01 2025 Foreman Packaging Automation <packaging@theforeman.org> - 1.38.27-1
- Update to 1.38.27

* Sun May 25 2025 Foreman Packaging Automation <packaging@theforeman.org> - 1.38.23-1
- Update to 1.38.23

* Wed May 21 2025 Foreman Packaging Automation <packaging@theforeman.org> - 1.38.20-1
- Update to 1.38.20

* Sun May 18 2025 Foreman Packaging Automation <packaging@theforeman.org> - 1.38.18-1
- Update to 1.38.18

* Wed May 14 2025 Foreman Packaging Automation <packaging@theforeman.org> - 1.38.15-1
- Update to 1.38.15

* Sun May 11 2025 Foreman Packaging Automation <packaging@theforeman.org> - 1.38.13-1
- Update to 1.38.13

* Wed May 07 2025 Foreman Packaging Automation <packaging@theforeman.org> - 1.38.10-1
- Update to 1.38.10

* Sun May 04 2025 Foreman Packaging Automation <packaging@theforeman.org> - 1.38.8-1
- Update to 1.38.8

* Wed Apr 30 2025 Foreman Packaging Automation <packaging@theforeman.org> - 1.38.5-1
- Update to 1.38.5

* Sun Apr 27 2025 Foreman Packaging Automation <packaging@theforeman.org> - 1.38.3-1
- Update to 1.38.3

* Mon Mar 31 2025 Odilon Sousa <osousa@redhat.com> - 1.37.6-2
- Rebuild against python3.12

* Wed Mar 05 2025 Foreman Packaging Automation <packaging@theforeman.org> - 1.37.6-1
- Update to 1.37.6

* Wed Feb 26 2025 Foreman Packaging Automation <packaging@theforeman.org> - 1.37.2-1
- Update to 1.37.2

* Wed Feb 26 2025 Foreman Packaging Automation <packaging@theforeman.org> - 1.37.1-1
- Update to 1.37.1

* Sun Feb 23 2025 Foreman Packaging Automation <packaging@theforeman.org> - 1.36.26-1
- Update to 1.36.26

* Sun Feb 16 2025 Foreman Packaging Automation <packaging@theforeman.org> - 1.36.21-1
- Update to 1.36.21

* Wed Feb 05 2025 Foreman Packaging Automation <packaging@theforeman.org> - 1.36.13-1
- Update to 1.36.13

* Wed Jan 29 2025 Foreman Packaging Automation <packaging@theforeman.org> - 1.36.8-1
- Update to 1.36.8

* Sun Jan 26 2025 Foreman Packaging Automation <packaging@theforeman.org> - 1.36.6-1
- Update to 1.36.6

* Wed Jan 22 2025 Foreman Packaging Automation <packaging@theforeman.org> - 1.36.3-1
- Update to 1.36.3

* Sun Jan 19 2025 Foreman Packaging Automation <packaging@theforeman.org> - 1.36.2-1
- Update to 1.36.2

* Wed Jan 15 2025 Foreman Packaging Automation <packaging@theforeman.org> - 1.35.99-1
- Update to 1.35.99

* Sun Jan 12 2025 Foreman Packaging Automation <packaging@theforeman.org> - 1.35.97-1
- Update to 1.35.97

* Fri Jan 10 2025 Foreman Packaging Automation <packaging@theforeman.org> - 1.35.96-1
- Update to 1.35.96

* Wed Jan 08 2025 Foreman Packaging Automation <packaging@theforeman.org> - 1.35.94-1
- Update to 1.35.94

* Mon Jan 06 2025 Foreman Packaging Automation <packaging@theforeman.org> - 1.35.92-1
- Update to 1.35.92

* Wed Dec 25 2024 Foreman Packaging Automation <packaging@theforeman.org> - 1.35.87-1
- Update to 1.35.87

* Sun Dec 22 2024 Foreman Packaging Automation <packaging@theforeman.org> - 1.35.86-1
- Update to 1.35.86

* Wed Dec 18 2024 Foreman Packaging Automation <packaging@theforeman.org> - 1.35.83-1
- Update to 1.35.83

* Mon Dec 16 2024 Foreman Packaging Automation <packaging@theforeman.org> - 1.35.81-1
- Update to 1.35.81

* Wed Dec 11 2024 Foreman Packaging Automation <packaging@theforeman.org> - 1.35.78-1
- Update to 1.35.78

* Sun Dec 01 2024 Foreman Packaging Automation <packaging@theforeman.org> - 1.35.71-1
- Update to 1.35.71

* Wed Nov 27 2024 Foreman Packaging Automation <packaging@theforeman.org> - 1.35.70-1
- Update to 1.35.70

* Wed Nov 20 2024 Foreman Packaging Automation <packaging@theforeman.org> - 1.35.65-1
- Update to 1.35.65

* Wed Nov 13 2024 Foreman Packaging Automation <packaging@theforeman.org> - 1.35.59-1
- Update to 1.35.59

* Sun Nov 03 2024 Foreman Packaging Automation <packaging@theforeman.org> - 1.35.54-1
- Update to 1.35.54

* Wed Oct 30 2024 Foreman Packaging Automation <packaging@theforeman.org> - 1.35.51-1
- Update to 1.35.51

* Sun Oct 27 2024 Foreman Packaging Automation <packaging@theforeman.org> - 1.35.49-1
- Update to 1.35.49

* Wed Oct 23 2024 Foreman Packaging Automation <packaging@theforeman.org> - 1.35.46-1
- Update to 1.35.46

* Mon Oct 21 2024 Foreman Packaging Automation <packaging@theforeman.org> - 1.35.44-1
- Update to 1.35.44

* Tue Jan 16 2024 Odilon Sousa <osousa@redhat.com> - 1.21.35-9
- Remove SCL bits

* Tue Dec 12 2023 Patrick Creech <pcreech@redhat.com> - 1.21.35-8
- Rollback overzealous obsoletes

* Tue Nov 21 2023 Patrick Creech <pcreech@redhat.com> - 1.21.35-7
- Add python39 obsoletes to package

* Wed Nov 15 2023 Patrick Creech <pcreech@redhat.com> - 1.21.35-6
- Don't use epoch for dateutil dependency if we aren't using system python

* Sat Nov 11 2023 Odilon Sousa <osousa@redhat.com> - 1.21.35-5
- Build against python 3.11

* Thu May 12 2022 Satoe Imaishi <simaishi@redhat.com> - 1.21.35-4
- Add epoch for python-dateutil requires for el9

* Fri Apr 22 2022 Yanis Guenane <yguenane@redhat.com> - 1.21.35-3
- Build against python 3.9

* Wed Oct 27 2021 Evgeni Golov - 1.21.35-2
- Rebuild against Python 3.8

* Fri Sep 03 2021 Evgeni Golov - 1.21.35-1
- Initial package.
