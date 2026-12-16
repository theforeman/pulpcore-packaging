%global python3_pkgversion 3.12
%global __python3 /usr/bin/python3.12
%global pypi_name opentelemetry_exporter_otlp_proto_http

Name:           python%{python3_pkgversion}-%{pypi_name}
Version:        1.45.3
Release:        2%{?dist}
Summary:        OpenTelemetry Collector Protobuf over HTTP Exporter

# Check if the automatically generated License and its spelling is correct for Fedora
# https://docs.fedoraproject.org/en-US/packaging-guidelines/LicensingGuidelines/
License:        Apache-2.0
URL:            https://github.com/open-telemetry/opentelemetry-python/tree/main/exporter/opentelemetry-exporter-otlp-proto-http
Source:         https://files.pythonhosted.org/packages/source/o/%{pypi_name}/%{pypi_name}-%{version}.tar.gz

BuildArch:      noarch
BuildRequires:  python%{python3_pkgversion}-devel
BuildRequires:  python%{python3_pkgversion}-pip
BuildRequires:  python%{python3_pkgversion}-hatchling
BuildRequires:  python%{python3_pkgversion}-tomli

Requires:       python%{python3_pkgversion}-googleapis-common-protos >= 1.52
Requires:       python%{python3_pkgversion}-googleapis-common-protos < 2
Requires:       python%{python3_pkgversion}-opentelemetry_api >= 1.15
Requires:       python%{python3_pkgversion}-opentelemetry_api < 2
Requires:       python%{python3_pkgversion}-opentelemetry_exporter_http_transport == 0.66b3
Requires:       python%{python3_pkgversion}-opentelemetry_exporter_otlp_common == 0.66b3
Requires:       python%{python3_pkgversion}-opentelemetry_exporter_otlp_proto_common == 1.45.3
Requires:       python%{python3_pkgversion}-opentelemetry_proto == 1.45.3
Requires:       python%{python3_pkgversion}-opentelemetry_sdk >= 1.45.3
Requires:       python%{python3_pkgversion}-opentelemetry_sdk < 1.46
Requires:       python%{python3_pkgversion}-requests >= 2.7
Requires:       python%{python3_pkgversion}-requests < 3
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
%{python3_sitelib}/opentelemetry/exporter/otlp/proto/http/
%{python3_sitelib}/%{pypi_name}-%{version}.dist-info/


%changelog
* Wed Dec 16 2026 Odilon Sousa <osousa@redhat.com> - 1.45.3-2
- Use the RPM package names for the HTTP transport and OTLP common dependencies.

* Sun Dec 13 04:21:01 UTC 2026 Foreman Packaging Automation <packaging@theforeman.org> - 1.45.3-1
- Update to 1.45.3

* Sat Oct 31 2026 Odilon Sousa <osousa@redhat.com> - 1.45.2-1
- Update to 1.45.2 and align its OpenTelemetry runtime dependencies.
- Match the protocol common, proto, and SDK pins to upstream 1.45.2 metadata.

* Fri Sep 18 14:13:26 UTC 2026 Foreman Packaging Automation <packaging@theforeman.org> - 1.44.0-1
- Update to 1.44.0

* Thu Jul 30 2026 Odilon Sousa <osousa@redhat.com> - 1.40.0-2
- Bump release for EL10 rebuild

* Wed Apr 15 2026 Foreman Packaging Automation <packaging@theforeman.org> - 1.40.0-1
- Update to 1.40.0

* Wed Oct 22 2025 Foreman Packaging Automation <packaging@theforeman.org> - 1.36.0-1
- Update to 1.36.0

* Fri Apr 25 2025 Foreman Packaging Automation <packaging@theforeman.org> - 1.30.0-1
- Update to 1.30.0

* Wed Apr 09 2025 Odilon Sousa <osousa@redhat.com> - 1.27.0-3
- Add obsoletes for python3.11 package

* Tue Apr 01 2025 Odilon Sousa <osousa@redhat.com> - 1.27.0-2
- Rebuild against python3.12

* Tue Oct 01 2024 Foreman Packaging Automation <packaging@theforeman.org> - 1.27.0-1
- Update to 1.27.0

* Tue Sep 17 2024 Odilon Sousa <osousa@redhat.com> - 1.23.0-2
- Update requirements with macro %version to match all opentelemetry packages

* Mon Sep 16 2024 Foreman Packaging Automation <packaging@theforeman.org> - 1.23.0-1
- Update to 1.23.0

* Fri Nov 17 2023 Odilon Sousa <osousa@redhat.com> - 1.19.0-5
- Obsolete python39 packages for a smooth upgrade

* Sat Nov 11 2023 Odilon Sousa <osousa@redhat.com> - 1.19.0-4
- Build against python 3.11

* Tue Aug 08 2023 Odilon Sousa <osousa@redhat.com> - 1.19.0-3
- Update opentelemetry dependency names

* Tue Aug 08 2023 Odilon Sousa <osousa@redhat.com> - 1.19.0-2
- Update googleapis-common-protos requirement

* Wed Jul 26 2023 Odilon Sousa - 1.19.0-1
- Initial package.
