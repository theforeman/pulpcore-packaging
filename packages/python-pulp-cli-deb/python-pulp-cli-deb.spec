
%global __python3 /usr/bin/python3.12
%global python3_pkgversion 3.12

# Created by pyp2rpm-3.3.7
%global pypi_name pulp-cli-deb
%global pkg_name pulp_cli_deb

Name:           python%{python3_pkgversion}-%{pypi_name}
Version:        0.6.0
Release:        1%{?dist}
Summary:        Command line interface (CLI) for Pulp's pulp_deb plugin.

License:        GPLv2+
URL:            https://github.com/pulp/pulp-cli-deb
Source0:        https://files.pythonhosted.org/packages/source/p/%{pkg_name}/%{pkg_name}-%{version}.tar.gz
BuildArch:      noarch

BuildRequires:  python%{python3_pkgversion}-devel
BuildRequires:  python%{python3_pkgversion}-pip
BuildRequires:  python%{python3_pkgversion}-packaging
BuildRequires:  python%{python3_pkgversion}-setuptools
BuildRequires:  python%{python3_pkgversion}-wheel
BuildRequires:  pyproject-rpm-macros

Requires:       python%{python3_pkgversion}-pulp-cli >= 0.32.4
Requires:       python%{python3_pkgversion}-pulp-cli < 0.42
Requires:       python%{python3_pkgversion}-pulp-glue-deb == 0.6.0

%{?python_provide:%python_provide python%{python3_pkgversion}-%{pypi_name}}

Provides:       %{pypi_name} = %{version}

Obsoletes:      python3.11-%{pypi_name} < %{version}-%{release}

%description
%{summary}



%prep
set -ex
%autosetup -n %{pkg_name}-%{version}
# Allow the validated pulp-cli 0.41 series in generated Python metadata.
sed -i 's/pulp-cli<0\.41,/pulp-cli<0.42,/' pyproject.toml


%build
set -ex
%pyproject_wheel


%install
set -ex
%pyproject_install


%files -n python%{python3_pkgversion}-%{pypi_name}
%{python3_sitelib}/pulpcore
%{python3_sitelib}/%{pkg_name}-%{version}.dist-info/


%changelog
* Tue Dec 29 13:44:14 UTC 2026 Foreman Packaging Automation <packaging@theforeman.org> - 0.6.0-1
- Update to 0.6.0

* Wed Nov 11 2026 Foreman Packaging Automation <packaging@theforeman.org> - 0.5.0-2
- Allow pulp-cli 0.41 series after compatibility validation

* Tue Sep 15 17:54:54 UTC 2026 Foreman Packaging Automation <packaging@theforeman.org> - 0.5.0-1
- Update to 0.5.0

* Fri Jul 31 2026 Odilon Sousa <osousa@redhat.com> - 0.4.4-3
- Bump release for EL10 rebuild

* Fri May 29 2026 Odilon Sousa <osousa@redhat.com> - 0.4.4-2
- Relax pulp-cli upper bound to < 0.40 (upstream: pulp-cli<0.40,>=0.23.2)

* Thu May 14 2026 Foreman Packaging Automation <packaging@theforeman.org> - 0.4.4-1
- Update to 0.4.4

* Fri Apr 17 2026 Foreman Packaging Automation <packaging@theforeman.org> - 0.4.3-1
- Update to 0.4.3
- Update pulp-cli upper bound to < 0.38 (upstream pins <0.38)
- Fix Source URL and %prep dir to use pkg_name (underscores) for PyPI compatibility

* Mon Oct 20 2025 Foreman Packaging Automation <packaging@theforeman.org> - 0.4.1-1
- Update to 0.4.1

* Thu May 08 2025 Foreman Packaging Automation <packaging@theforeman.org> - 0.3.3-1
- Update to 0.3.3

* Tue Apr 08 2025 Odilon Sousa <osousa@redhat.com> - 0.3.2-3
- Add obsoletes for python3.11 package

* Wed Apr 02 2025 Odilon Sousa <osousa@redhat.com> - 0.3.2-2
- Rebuild against python3.12

* Thu Feb 27 2025 Foreman Packaging Automation <packaging@theforeman.org> - 0.3.2-1
- Update to 0.3.2

* Wed Jan 22 2025 Foreman Packaging Automation <packaging@theforeman.org> - 0.3.1-1
- Update to 0.3.1

* Wed Oct 02 2024 Foreman Packaging Automation <packaging@theforeman.org> - 0.3.0-1
- Update to 0.3.0

* Tue Aug 27 2024 Quirin Pamp <pamp@atix.de> - 0.2.0-2
- Use version macro for python-pulp-glue-deb dependency

* Tue Aug 06 2024 Odilon Sousa <osousa@redhat.com> - 0.2.0-1
- Release python-pulp-cli-deb 0.2.0

* Fri May 17 2024 Odilon Sousa <osousa@redhat.com> - 0.1.0-1
- Release python-pulp-cli-deb 0.1.0

* Thu Feb 29 2024 Quirin Pamp <pamp@atix.de> - 0.0.7-1
- Update python-pulp-cli-deb to 0.0.7.

* Tue Jan 16 2024 Odilon Sousa <osousa@redhat.com> - 0.0.5-4
- Remove SCL bits

* Fri Nov 17 2023 Odilon Sousa <osousa@redhat.com> - 0.0.5-3
- Obsolete python39 packages for a smooth upgrade

* Thu Nov 16 2023 Odilon Sousa <osousa@redhat.com> - 0.0.5-2
- Rebuild against python 3.11

* Thu Sep 14 2023 Quirin Pamp <pamp@atix.de> - 0.0.5-1
- Update python-pulp-cli-deb to 0.0.5.

* Fri Sep 16 2022 Markus Bucher <bucher@atix.de> - 0.0.2-4
- Bumping release for better upgrade from 3.16 to 3.18

* Thu Sep 15 2022 Markus Bucher <bucher@atix.de> - 0.0.2-3
- Obsolete the old Python 3.8 package for smooth upgrade

* Fri Apr 22 2022 Yanis Guenane <yguenane@redhat.com> - 0.0.2-2
- Build against python 3.9

* Mon Dec 27 2021 Quirin Pamp <pamp@atix.de> - 0.0.2-1
- Release version 0.0.2.

* Fri Nov 05 2021 Maarten Beeckmans <maartenb@inuits.eu> - 0.0.1-1
- Initial package.
