%global python3_pkgversion 3.12
%global __python3 /usr/bin/python3.12
%global pypi_name opentelemetry_semantic_conventions

Name:           python%{python3_pkgversion}-%{pypi_name}
Version:        0.66b3
Release:        1%{?dist}
Summary:        OpenTelemetry Semantic Conventions

# Check if the automatically generated License and its spelling is correct for Fedora
# https://docs.fedoraproject.org/en-US/packaging-guidelines/LicensingGuidelines/
License:        Apache-2.0
URL:            https://github.com/open-telemetry/opentelemetry-python/blob/main/opentelemetry-semantic-conventions/
Source:         https://files.pythonhosted.org/packages/source/o/%{pypi_name}/%{pypi_name}-%{version}.tar.gz

BuildArch:      noarch
BuildRequires:  python%{python3_pkgversion}-devel
BuildRequires:  python%{python3_pkgversion}-pip
BuildRequires:  python%{python3_pkgversion}-hatchling
BuildRequires:  python%{python3_pkgversion}-tomli
Requires:       python%{python3_pkgversion}-opentelemetry-api == 1.45.3
Requires:       python%{python3_pkgversion}-typing-extensions >= 4.5.0

%{?python_provide:%python_provide python%{python3_pkgversion}-%{pypi_name}}

Obsoletes:      python3.11-%{pypi_name} < %{version}-%{release}

%description
%{summary}



%prep
set -ex
%autosetup -n %{pypi_name}-%{version}


%build
set -ex
%pyproject_wheel


%install
set -ex
%pyproject_install

%files -n python%{python3_pkgversion}-%{pypi_name}
%{python3_sitelib}/opentelemetry/semconv
%{python3_sitelib}/%{pypi_name}-%{version}.dist-info/


%changelog
* Wed Dec  9 04:23:11 UTC 2026 Foreman Packaging Automation <packaging@theforeman.org> - 0.66b3-1
- Update to 0.66b3

* Fri Oct 30 13:52:22 UTC 2026 Foreman Packaging Automation <packaging@theforeman.org> - 0.66b2-1
- Update to 0.66b2

* Fri Sep 18 14:13:28 UTC 2026 Foreman Packaging Automation <packaging@theforeman.org> - 0.65b0-1
- Update to 0.65b0

* Wed Jul 29 2026 Odilon Sousa <osousa@redhat.com> - 0.61b0-2
- Bump release for EL10 rebuild

* Wed Apr 15 2026 Foreman Packaging Automation <packaging@theforeman.org> - 0.61b0-1
- Update to 0.61b0

* Wed Oct 22 2025 Foreman Packaging Automation <packaging@theforeman.org> - 0.57b0-1
- Update to 0.57b0

* Fri Apr 25 2025 Foreman Packaging Automation <packaging@theforeman.org> - 0.51b0-1
- Update to 0.51b0

* Wed Apr 09 2025 Odilon Sousa <osousa@redhat.com> - 0.48b0-3
- Add obsoletes for python3.11 package

* Tue Apr 01 2025 Odilon Sousa <osousa@redhat.com> - 0.48b0-2
- Rebuild against python3.12

* Tue Oct 01 2024 Foreman Packaging Automation <packaging@theforeman.org> - 0.48b0-1
- Update to 0.48b0

* Mon Sep 16 2024 Foreman Packaging Automation <packaging@theforeman.org> - 0.44b0-1
- Update to 0.44b0

* Fri Nov 17 2023 Odilon Sousa <osousa@redhat.com> - 0.40b0-3
- Obsolete python39 packages for a smooth upgrade

* Sat Nov 11 2023 Odilon Sousa <osousa@redhat.com> - 0.40b0-2
- Build against python 3.11

* Wed Jul 26 2023 Odilon Sousa - 0.40b0-1
- Initial package.
