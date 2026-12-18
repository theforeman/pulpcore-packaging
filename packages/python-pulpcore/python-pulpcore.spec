%global __python3 /usr/bin/python3.12
%global python3_pkgversion 3.12

# Created by pyp2rpm-3.3.3
%global pypi_name pulpcore

Name:           python%{python3_pkgversion}-%{pypi_name}
Version:        3.118.12
Release:        1%{?dist}
Summary:        Pulp Django Application and Related Modules

License:        GPLv2+
URL:            https://pulpproject.org
Source0:        https://files.pythonhosted.org/packages/source/p/%{pypi_name}/%{pypi_name}-%{version}.tar.gz
Patch0:         0001-Mark-md5-usage-as-usedforsecurity-False.patch
BuildArch:      noarch

BuildRequires:  python%{python3_pkgversion}-devel
BuildRequires:  python%{python3_pkgversion}-setuptools >= 40.8.0
BuildRequires:  python%{python3_pkgversion}-pip
BuildRequires:  python%{python3_pkgversion}-packaging
BuildRequires:  python%{python3_pkgversion}-wheel >= 0.29.0
BuildRequires:  pyproject-rpm-macros


Requires:       python%{python3_pkgversion}-aiofiles >= 22.1
Requires:       python%{python3_pkgversion}-aiofiles <= 25.1.0
Requires:       python%{python3_pkgversion}-aiohttp >= 3.10.10
Requires:       python%{python3_pkgversion}-aiohttp < 3.15
Requires:       python%{python3_pkgversion}-asyncio-throttle >= 1.0
Requires:       python%{python3_pkgversion}-asyncio-throttle <= 1.0.2
Requires:       python%{python3_pkgversion}-backoff >= 2.1.2
Requires:       python%{python3_pkgversion}-backoff < 2.3
Requires:       python%{python3_pkgversion}-click >= 8.1.0
Requires:       python%{python3_pkgversion}-click < 8.6
Requires:       python%{python3_pkgversion}-cryptography >= 49.0.0
Requires:       python%{python3_pkgversion}-cryptography < 52.0
Requires:       python%{python3_pkgversion}-django >= 5.2.0
Requires:       python%{python3_pkgversion}-django < 5.3
Requires:       python%{python3_pkgversion}-django-filter >= 24.3
Requires:       python%{python3_pkgversion}-django-filter <= 26.1
Requires:       python%{python3_pkgversion}-django-guid >= 3.4.0
Requires:       python%{python3_pkgversion}-django-guid < 3.7
Requires:       python%{python3_pkgversion}-django-import-export >= 2.9
Requires:       python%{python3_pkgversion}-django-import-export < 5.0
Requires:       python%{python3_pkgversion}-django-lifecycle >= 1.0
Requires:       python%{python3_pkgversion}-django-lifecycle <= 1.3.0
Requires:       python%{python3_pkgversion}-djangorestframework >= 3.14.0
Requires:       python%{python3_pkgversion}-djangorestframework < 3.19
Requires:       python%{python3_pkgversion}-djangorestframework-queryfields >= 1.0
Requires:       python%{python3_pkgversion}-djangorestframework-queryfields <= 1.1.0
Requires:       python%{python3_pkgversion}-drf-access-policy >= 1.1.2
Requires:       python%{python3_pkgversion}-drf-access-policy < 1.5.1
Requires:       python%{python3_pkgversion}-drf-nested-routers >= 0.93.4
Requires:       python%{python3_pkgversion}-drf-nested-routers <= 0.95.3
Requires:       python%{python3_pkgversion}-drf-spectacular >= 0.27.2
Requires:       python%{python3_pkgversion}-drf-spectacular < 0.30
Requires:       python%{python3_pkgversion}-dynaconf >= 3.3.0
Requires:       python%{python3_pkgversion}-dynaconf < 3.4
Requires:       python%{python3_pkgversion}-gitpython >= 3.1.24
Requires:       python%{python3_pkgversion}-gitpython < 3.3
Requires:       python%{python3_pkgversion}-gunicorn >= 22.0
Requires:       python%{python3_pkgversion}-gunicorn < 26.3.0
Requires:       python%{python3_pkgversion}-jinja2 >= 3.1
Requires:       python%{python3_pkgversion}-jinja2 <= 3.1.6
Requires:       python%{python3_pkgversion}-jq >= 1.6.0
Requires:       python%{python3_pkgversion}-jq < 1.13.0
Requires:       python%{python3_pkgversion}-json_stream >= 2.3.2
Requires:       python%{python3_pkgversion}-json_stream < 2.6
Requires:       python%{python3_pkgversion}-opentelemetry_api >= 1.27.0
Requires:       python%{python3_pkgversion}-opentelemetry_api < 1.46
Requires:       python%{python3_pkgversion}-opentelemetry_exporter_otlp_proto_http >= 1.27.0
Requires:       python%{python3_pkgversion}-opentelemetry_exporter_otlp_proto_http < 1.46
Requires:       python%{python3_pkgversion}-opentelemetry_sdk >= 1.27.0
Requires:       python%{python3_pkgversion}-opentelemetry_sdk < 1.46
Requires:       python%{python3_pkgversion}-protobuf >= 4.21.1
Requires:       python%{python3_pkgversion}-protobuf < 8.0
Requires:       python%{python3_pkgversion}-psycopg >= 3.3.4
Requires:       python%{python3_pkgversion}-psycopg < 3.4
Requires:       python%{python3_pkgversion}-pulp-glue >= 0.35.0
Requires:       python%{python3_pkgversion}-pulp-glue < 0.42
Requires:       python%{python3_pkgversion}-pygtrie >= 2.5
Requires:       python%{python3_pkgversion}-pygtrie < 2.7
Requires:       python%{python3_pkgversion}-pyOpenSSL >= 26.3.0
Requires:       python%{python3_pkgversion}-pyOpenSSL < 27.0
Requires:       python%{python3_pkgversion}-pyparsing >= 3.1.0
Requires:       python%{python3_pkgversion}-pyparsing < 3.4
Requires:       python%{python3_pkgversion}-pysequoia >= 0.1.36
Requires:       python%{python3_pkgversion}-pysequoia < 0.2.0
Requires:       python%{python3_pkgversion}-pyyaml >= 5.1.1
Requires:       python%{python3_pkgversion}-pyyaml < 6.1
Requires:       python%{python3_pkgversion}-redis >= 4.3.0
Requires:       python%{python3_pkgversion}-redis < 8.2
Requires:       python%{python3_pkgversion}-tablib >= 3.5.0
Requires:       python%{python3_pkgversion}-tablib < 4.0
Requires:       python%{python3_pkgversion}-url-normalize >= 1.4.3
Requires:       python%{python3_pkgversion}-url-normalize < 3.1
Requires:       python%{python3_pkgversion}-uuid6 >= 2023.5.2
Requires:       python%{python3_pkgversion}-uuid6 <= 2025.0.1
Requires:       python%{python3_pkgversion}-whitenoise >= 5.0
Requires:       python%{python3_pkgversion}-whitenoise < 6.13.0
Requires:       python%{python3_pkgversion}-yarl >= 1.12.0
Requires:       python%{python3_pkgversion}-yarl < 1.26
# update-deps: preserve-require
Requires:       python%{python3_pkgversion}-psycopg_c >= 3.3.4
# update-deps: preserve-require
Requires:       python%{python3_pkgversion}-psycopg_c < 3.4
Conflicts:      python%{python3_pkgversion}-django == 5.0
Conflicts:      python%{python3_pkgversion}-django == 5.1
Conflicts:      python%{python3_pkgversion}-drf-access-policy >= 1.5.1
Conflicts:      python%{python3_pkgversion}-tablib == 3.6

%{?python_provide:%python_provide python%{python3_pkgversion}-%{pypi_name}}

Obsoletes:      python3.11-%{pypi_name} < %{version}-%{release}

Provides:       %{pypi_name} = %{version}

Obsoletes:      python3.11-pulp-file < 1.16.0-1
Provides:       python%{python3_pkgversion}-pulp-file = %{version}
Provides:       pulpcore-plugin(file) = %{version}

Obsoletes:      python3.11-pulp-certguard < 1.8.0-1
Provides:       python%{python3_pkgversion}-pulp-certguard = %{version}
Provides:       pulpcore-plugin(certguard) = %{version}

# this is a soft-dependency in certguard, but for Katello we always want it


%description
Pulp is a platform for managing repositories of content, such as software
packages, and pushing that content out to large numbers of consumers.

Using Pulp you can:
- Locally mirror all or part of a repository
- Host your own content in a new repository
- Manage content from multiple sources in one place
- Promote content through different repos in an organized way


%package -n python%{python3_pkgversion}-%{pypi_name}+s3
Summary:        Metapackage for the Pulpcore S3 storage extra
Requires:       python%{python3_pkgversion}-%{pypi_name} = %{version}-%{release}
Requires:       python%{python3_pkgversion}-django-storages+boto3
Provides:       pulpcore-storage-s3 = %{version}-%{release}

%description -n python%{python3_pkgversion}-%{pypi_name}+s3
This metapackage installs Pulpcore's optional dependencies for S3 and
S3-compatible object storage. It contains no code.

%files -n python%{python3_pkgversion}-%{pypi_name}+s3
%ghost %{python3_sitelib}/%{pypi_name}-%{version}.dist-info/



%prep
set -ex
%autosetup -p1 -n %{pypi_name}-%{version}
# Remove bundled egg-info
rm -rf %{pypi_name}.egg-info

# Fix PEP 639 license field (RHEL 9 pip does not support SPDX string format)
sed -i 's/^license = "\(.*\)"/license = {text = "\1"}/' pyproject.toml

# Replace the binary wheel extra with the separately packaged C distribution.
sed -i 's/psycopg\[binary\]/psycopg-c/' pyproject.toml
# Keep automatic Python requirements aligned with the RPM glue 0.41 allowance.
sed -i 's/pulp-glue>=0\.35\.0,<0\.41/pulp-glue>=0.35.0,<0.42/' pyproject.toml


%build
set -ex
%pyproject_wheel


%install
set -ex
%pyproject_install


%files -n python%{python3_pkgversion}-%{pypi_name}
%{_bindir}/pulpcore-content
%{_bindir}/pulpcore-api
%{_bindir}/pulpcore-manager
%{_bindir}/pulpcore-worker
%{python3_sitelib}/%{pypi_name}
%{python3_sitelib}/pulp_certguard
%{python3_sitelib}/pulp_file
%{python3_sitelib}/%{pypi_name}-%{version}.dist-info/


%changelog
* Fri Dec 18 18:21:55 UTC 2026 Foreman Packaging Automation <packaging@theforeman.org> - 3.118.12-1
- Update to 3.118.12

* Thu Dec 17 12:26:32 UTC 2026 Foreman Packaging Automation <packaging@theforeman.org> - 3.118.11-1
- Update to 3.118.11

* Tue Dec 15 20:04:55 UTC 2026 Foreman Packaging Automation <packaging@theforeman.org> - 3.118.10-1
- Update to 3.118.10

* Wed Nov 11 2026 Odilon Sousa <osousa@redhat.com> - 3.118.7-1
- Release python-pulpcore 3.118.7
- Provide Python packaging for EL9 pyproject RPM metadata processing

* Wed Nov 11 2026 Foreman Packaging Automation <packaging@theforeman.org> - 3.118.6-4
- Allow pulp-glue 0.41 series after compatibility validation

* Thu Nov  5 21:01:27 UTC 2026 Foreman Packaging Automation <packaging@theforeman.org> - 3.118.6-1
- Update to 3.118.6

* Tue Oct 27 12:04:17 UTC 2026 Foreman Packaging Automation <packaging@theforeman.org> - 3.118.5-1
- Update to 3.118.5

* Thu Oct 22 21:48:25 UTC 2026 Odilon Sousa <osousa@redhat.com> - 3.118.4-2
- Remove the obsolete GitPython >= 3.2 conflict

* Thu Oct 22 12:12:23 UTC 2026 Foreman Packaging Automation <packaging@theforeman.org> - 3.118.4-1
- Update to 3.118.4
- Retain the explicit psycopg_c runtime requirements for OCI images

* Mon Oct 19 13:10:30 UTC 2026 Odilon Sousa <osousa@redhat.com> - 3.118.3-2
- Restore psycopg_c runtime dependency for OCI images

* Mon Oct 19 12:02:35 UTC 2026 Foreman Packaging Automation <packaging@theforeman.org> - 3.118.3-1
- Update to 3.118.3

* Sat Oct 03 2026 Jakub Duchek <jakduch@users.noreply.github.com> - 3.118.1-4
- Add the S3 storage extra metapackage

* Thu Oct 01 2026 Odilon Sousa <osousa@redhat.com> - 3.118.1-3
- Restore psycopg_c runtime dependency for OCI images
- Declare psycopg-c in wheel metadata for RPM rich dependency generation

* Tue Sep 22 19:36:30 UTC 2026 Odilon Sousa <osousa@redhat.com> - 3.118.1-2
- Remove the stale pygtrie conflict; pulpcore supports pygtrie 2.6

* Tue Sep 22 13:47:16 UTC 2026 Foreman Packaging Automation <packaging@theforeman.org> - 3.118.1-1
- Update to 3.118.1

* Thu Sep 17 17:34:33 UTC 2026 Foreman Packaging Automation <packaging@theforeman.org> - 3.118.0-1
- Update to 3.118.0

* Thu Sep 03 2026 Odilon Sousa <osousa@redhat.com> - 3.105.19-1
- Release python-pulpcore 3.105.19

* Thu Aug 27 2026 Odilon Sousa <osousa@redhat.com> - 3.105.17-1
- Update to 3.105.17
- Bump cryptography to >= 49.0.0, < 51.0 and pyOpenSSL to >= 26.3.0 (PQC support)
- Bump psycopg/psycopg_c lower bound to 3.3.4
- Replace gnupg Requires with pysequoia >= 0.1.33, < 0.2

* Mon Aug 24 20:07:03 UTC 2026 Foreman Packaging Automation <packaging@theforeman.org> - 3.105.16-1
- Update to 3.105.16

* Tue Aug 11 2026 Foreman Packaging Automation <packaging@theforeman.org> - 3.105.15-1
- Update to 3.105.15

* Fri Jul 31 2026 Odilon Sousa <osousa@redhat.com> - 3.105.12-3
- Bump release for EL10 rebuild

* Mon Jul 20 2026 Zach Huntington-Meath <zhunting@redhat.com> - 3.105.12-2
- Drop importlib-metadata requirement

* Mon Jul 20 2026 Foreman Packaging Automation <packaging@theforeman.org> - 3.105.12-1
- Update to 3.105.12
- Sync aiohttp upper bound with upstream pyproject.toml: < 3.14 -> < 3.15

* Fri Jun 12 2026 Foreman Packaging Automation <packaging@theforeman.org> - 3.105.9-1
- Update to 3.105.9

* Fri May 29 2026 Odilon Sousa <osousa@redhat.com> - 3.105.7-2
- Relax pulp-glue upper bound to < 0.40 (upstream requires pulp-glue<0.40,>=0.30.0)

* Thu May 14 2026 Foreman Packaging Automation <packaging@theforeman.org> - 3.105.7-1
- Update to 3.105.7

* Tue May 05 2026 Foreman Packaging Automation <packaging@theforeman.org> - 3.105.6-1
- Update to 3.105.6
- Drop control-socket patch (now included upstream in 3.105.6, pulp/pulpcore#7574)

* Mon May 04 2026 Odilon Sousa <osousa@redhat.com> - 3.105.5-1
- Update to 3.105.5
- Add patch for --control-socket option in pulpcore-api and pulpcore-content (pulp/pulpcore#7574)

* Thu Apr 23 2026 Foreman Packaging Automation <packaging@theforeman.org> - 3.105.4-1
- Update to 3.105.4

* Fri Apr 17 2026 Foreman Packaging Automation <packaging@theforeman.org> - 3.105.3-1
- Update to 3.105.3
- Remove PyOpenSSL sed patch: upstream 3.105.3 already ships PyOpenSSL<27.0

* Tue Apr 14 2026 Foreman Packaging Automation <packaging@theforeman.org> - 3.105.0-1
- Update to 3.105.0
- Fix PEP 639 license field for RHEL 9 pip compatibility
- Add gitpython >= 3.1.24, < 3.2 (new upstream dep)
- Sync Requires bounds with upstream 3.105.0 pyproject.toml: aiofiles, aiohttp,
  click, django, django-filter, django-lifecycle, drf-nested-routers, dynaconf,
  gnupg, gunicorn, jinja2, json_stream, jq, opentelemetry-*, psycopg, psycopg_c,
  pulp-glue, pyparsing, redis, tablib, whitenoise, yarl
- Relax PyOpenSSL to < 27.0 (upstream 3.105.0 pins < 26.0 but staging has 26.x)

* Thu Apr 09 2026 Odilon Sousa <osousa@redhat.com> - 3.85.15-4
- Add python3.12-setuptools as runtime Requires (provides distutils shim for Python 3.12, required by pulpcore/app/tasks/export.py)

* Wed Apr 08 2026 Odilon Sousa <osousa@redhat.com> - 3.85.15-3
- Relax jq constraint to < 1.11.0 (upstream pulpcore 3.85 allows < 1.11.0)

* Mon Apr 06 2026 Odilon Sousa <osousa@redhat.com> - 3.85.15-2
- Relax cryptography constraint to < 47.0 (upstream pyproject.toml allows < 47)

* Wed Mar 25 2026 Foreman Packaging Automation <packaging@theforeman.org> - 3.85.15-1
- Update to 3.85.15
- Relax PyOpenSSL constraint to < 27.0 (upstream raised ceiling in 3.85.15)

* Wed Mar 25 2026 Odilon Sousa <osousa@redhat.com> - 3.85.13-2
- Relax drf-spectacular constraint to allow 0.27.2 through 0.29.x

* Wed Mar 11 2026 Foreman Packaging Automation <packaging@theforeman.org> - 3.85.13-1
- Update to 3.85.13

* Mon Mar 09 2026 Foreman Packaging Automation <packaging@theforeman.org> - 3.85.12-1
- Update to 3.85.12

* Sat Jan 31 2026 Foreman Packaging Automation <packaging@theforeman.org> - 3.85.9-1
- Update to 3.85.9

* Wed Jan 28 2026 Odilon Sousa <osousa@redhat.com> - 3.85.7-2
- Update aiodns requirement

* Mon Jan 05 2026 Foreman Packaging Automation <packaging@theforeman.org> - 3.85.7-1
- Update to 3.85.7

* Thu Dec 11 2025 Foreman Packaging Automation <packaging@theforeman.org> - 3.85.4-1
- Update to 3.85.4

* Fri Nov 21 2025 Foreman Packaging Automation <packaging@theforeman.org> - 3.85.3-1
- Update to 3.85.3

* Tue Oct 28 2025 Odilon Sousa <osousa@redhat.com> - 3.85.1-2
- Allow newer version of PyYAML

* Mon Sep 22 2025 Foreman Packaging Automation <packaging@theforeman.org> - 3.85.1-1
- Update to 3.85.1

* Wed Sep 10 2025 Foreman Packaging Automation <packaging@theforeman.org> - 3.73.15-1
- Update to 3.73.15

* Mon Jul 14 2025 Evgeni Golov - 3.73.14-2
- drop libexec wrappers, nobody uses them anymore

* Mon Jun 30 2025 Foreman Packaging Automation <packaging@theforeman.org> - 3.73.14-1
- Update to 3.73.14

* Wed Jun 11 2025 Foreman Packaging Automation <packaging@theforeman.org> - 3.73.12-1
- Update to 3.73.12

* Thu Jun 05 2025 Foreman Packaging Automation <packaging@theforeman.org> - 3.73.11-1
- Update to 3.73.11

* Wed May 07 2025 Foreman Packaging Automation <packaging@theforeman.org> - 3.73.9-1
- Update to 3.73.9

* Wed Apr 30 2025 Odilon Sousa <osousa@redhat.com> - 3.73.8-2
- Update requirement for pyparsing

* Fri Apr 25 2025 Foreman Packaging Automation <packaging@theforeman.org> - 3.73.8-1
- Update to 3.73.8

* Thu Apr 24 2025 Foreman Packaging Automation <packaging@theforeman.org> - 3.73.7-1
- Update to 3.73.7

* Wed Apr 23 2025 Foreman Packaging Automation <packaging@theforeman.org> - 3.73.6-1
- Update to 3.73.6

* Fri Apr 11 2025 Foreman Packaging Automation <packaging@theforeman.org> - 3.73.4-1
- Update to 3.73.4

* Tue Apr 08 2025 Odilon Sousa <osousa@redhat.com> - 3.73.3-2
- Add obsoletes for python3.11 package

* Fri Apr 04 2025 Foreman Packaging Automation <packaging@theforeman.org> - 3.73.3-1
- Update to 3.73.3

* Mon Mar 31 2025 Foreman Packaging Automation <packaging@theforeman.org> - 3.73.2-1
- Update to 3.73.2

* Wed Mar 05 2025 Foreman Packaging Automation <packaging@theforeman.org> - 3.63.11-1
- Update to 3.63.11

* Fri Feb 28 2025 Foreman Packaging Automation <packaging@theforeman.org> - 3.63.10-1
- Update to 3.63.10

* Fri Jan 31 2025 Foreman Packaging Automation <packaging@theforeman.org> - 3.63.9-1
- Update to 3.63.9

* Tue Jan 21 2025 Foreman Packaging Automation <packaging@theforeman.org> - 3.63.8-1
- Update to 3.63.8

* Thu Jan 09 2025 Foreman Packaging Automation <packaging@theforeman.org> - 3.63.7-1
- Update to 3.63.7

* Mon Dec 16 2024 Odilon Sousa <osousa@redhat.com> - 3.63.6-2
- Add a patch for FIPS compliency.

* Mon Dec 16 2024 Foreman Packaging Automation <packaging@theforeman.org> - 3.63.6-1
- Update to 3.63.6

* Thu Nov 28 2024 Foreman Packaging Automation <packaging@theforeman.org> - 3.63.4-1
- Update to 3.63.4

* Thu Nov 21 2024 Foreman Packaging Automation <packaging@theforeman.org> - 3.63.3-1
- Update to 3.63.3

* Wed Nov 13 2024 Foreman Packaging Automation <packaging@theforeman.org> - 3.63.2-1
- Update to 3.63.2

* Wed Oct 30 2024 Foreman Packaging Automation <packaging@theforeman.org> - 3.63.1-1
- Update to 3.63.1

* Wed Oct 09 2024 Odilon Sousa <osousa@redhat.com> - 3.63.0-3
- Add psycopg_c requirement

* Fri Oct 04 2024 Odilon Sousa <osousa@redhat.com> - 3.63.0-2
- Bump pulp-glue requirement

* Tue Oct 01 2024 Foreman Packaging Automation <packaging@theforeman.org> - 3.63.0-1
- Update to 3.63.0

* Wed Sep 18 2024 Foreman Packaging Automation <packaging@theforeman.org> - 3.49.20-1
- Update to 3.49.20

* Tue Sep 10 2024 Odilon Sousa <osousa@redhat.com> - 3.49.19-2
- Sync requirements with Pulp upstream requirements

* Tue Sep 03 2024 Foreman Packaging Automation <packaging@theforeman.org> - 3.49.19-1
- Update to 3.49.19

* Thu Aug 22 2024 Samir Jha <samirjha1525@gmail.com> - 3.49.17-2
- Apply patch to add indices to task table

* Mon Aug 12 2024 Foreman Packaging Automation <packaging@theforeman.org> - 3.49.17-1
- Update to 3.49.17

* Wed Aug 07 2024 Odilon Sousa <osousa@redhat.com> - 3.49.16-2
- Update requirement for python-cryptography

* Tue Aug 06 2024 Foreman Packaging Automation <packaging@theforeman.org> - 3.49.16-1
- Update to 3.49.16

* Wed Jul 31 2024 Odilon Sousa <osousa@redhat.com> - 3.49.15-1
- Release python-pulpcore 3.49.15

* Mon Jul 22 2024 Odilon Sousa <osousa@redhat.com> - 3.49.14-1
- Release python-pulpcore 3.49.14

* Mon May 27 2024 Odilon Sousa <osousa@redhat.com> - 3.49.10-1
- Release python-pulpcore 3.49.10

* Wed May 22 2024 Odilon Sousa <osousa@redhat.com> - 3.49.9-1
- Release python-pulpcore 3.49.9

* Wed May 22 2024 Odilon Sousa <osousa@redhat.com> - 3.49.8-2
- Relax pulp-glue requirements

* Fri May 17 2024 Odilon Sousa <osousa@redhat.com> - 3.49.8-1
- Release python-pulpcore 3.49.8

* Tue May 14 2024 Odilon Sousa <osousa@redhat.com> - 3.49.7-1
- Release python-pulpcore 3.49.7

* Wed May 08 2024 Odilon Sousa <osousa@redhat.com> - 3.49.6-1
- Update to 3.49.6

* Fri Apr 26 2024 Odilon Sousa <osousa@redhat.com> - 3.49.5-1
- Release python-pulpcore 3.49.5

* Thu Apr 18 2024 Evgeni Golov - 3.49.4-2
- Add rhsm dependency for certguard

* Tue Apr 16 2024 Evgeni Golov - 3.49.4-1
- Release python-pulpcore 3.49.4

* Mon Apr 15 2024 Patrick Creech <pcreech@redhat.com> - 3.49.3-2
- 'Provide' functionality for file and certguard plugins

* Wed Mar 27 2024 Odilon Sousa <osousa@redhat.com> - 3.49.3-1
- Release python-pulpcore 3.49.3

* Wed Mar 27 2024 Odilon Sousa <osousa@redhat.com> - 3.49.1-2
- Obsolete pulp-file and pulp-certguard

* Tue Mar 26 2024 Odilon Sousa <osousa@redhat.com> - 3.49.1-1
- Release python-pulpcore 3.49.1

* Tue Mar 05 2024 Odilon Sousa <osousa@redhat.com> - 3.39.11-1
- Release python-pulpcore 3.39.11

* Mon Jan 29 2024 Odilon Sousa <osousa@redhat.com> - 3.39.8-1
- Release python-pulpcore 3.39.8

* Mon Jan 29 2024 Odilon Sousa <osousa@redhat.com> - 3.39.4-3
- Fix wrappers on pulpcore package after scl removal

* Tue Jan 16 2024 Odilon Sousa <osousa@redhat.com> 3.39.4-2
- Remove SCL bits

* Wed Jan 03 2024 Odilon Sousa <osousa@redhat.com> - 3.39.4-1
- Release python-pulpcore 3.39.4

* Mon Dec 11 2023 Ian Ballou <ianballou67@gmail.com> - 3.39.3-1
- Update to 3.39.3

* Fri Nov 17 2023 Odilon Sousa <osousa@redhat.com> - 3.39.2-2
- Obsolete python39 packages for a smooth upgrade

* Wed Nov 08 2023 Odilon Sousa <osousa@redhat.com> - 3.39.2-1
- Release python-pulpcore 3.39.2

* Mon Nov 06 2023 Odilon Sousa <osousa@redhat.com> - 3.28.19-1
- Release python-pulpcore 3.28.19

* Wed Oct 18 2023 Odilon Sousa <osousa@redhat.com> - 3.28.18-1
- Release python-pulpcore 3.28.18

* Mon Oct 02 2023 Odilon Sousa <osousa@redhat.com> - 3.28.16-1
- Release python-pulpcore 3.28.16

* Wed Sep 20 2023 Odilon Sousa <osousa@redhat.com> - 3.28.15-1
- Release python-pulpcore 3.28.15

* Thu Aug 10 2023 Odilon Sousa <osousa@redhat.com> - 3.28.10-7
- Add opentelemetry_distro_otlp meta package requirement

* Wed Aug 09 2023 Odilon Sousa <osousa@redhat.com> - 3.28.10-6
- Remove psycopg binary extra, isn't needed in pulpcore

* Wed Aug 09 2023 Odilon Sousa <osousa@redhat.com> - 3.28.10-5
- Relax opentelemetry requirements

* Wed Aug 09 2023 Odilon Sousa <osousa@redhat.com> - 3.28.10-4
- Adjust python-uuid6 requirements

* Wed Aug 09 2023 Odilon Sousa <osousa@redhat.com> - 3.28.10-3
- Change django-filter requirement

* Tue Aug 08 2023 Odilon Sousa <osousa@redhat.com> - 3.28.10-2
- Remove python-django-currentuser dependency

* Tue Aug 08 2023 Odilon Sousa <osousa@redhat.com> - 3.28.10-1
- Release python-pulpcore 3.28.10

* Tue Feb 14 2023 Odilon Sousa <osousa@redhat.com> - 3.28.5-1
- Release python-pulpcore 3.28.5

* Tue Feb 14 2023 Odilon Sousa <osousa@redhat.com> - 3.22.2-4
- Fix django-import-export requirement for Pulpcore 3.22

* Tue Feb 14 2023 Odilon Sousa <osousa@redhat.com> - 3.22.2-3
- Update python-backoff requirement for Pulpcore package

* Mon Feb 13 2023 Odilon Sousa <osousa@redhat.com> - 3.22.2-2
- Bump pulpcore release to fix one dependency requirement

* Mon Feb 13 2023 Odilon Sousa <osousa@redhat.com> - 3.22.2-1
- Release python-pulpcore 3.22.2

* Fri Feb 03 2023 Odilon Sousa <osousa@redhat.com> - 3.21.5-1
- Release python-pulpcore 3.21.5

* Mon Jan 23 2023 Patrick Creech <pcreech@redhat.com> - 3.21.4-1
- Release python-pulpcore 3.21.4

* Tue Sep 20 2022 Odilon Sousa 3.21.0-1
- Update to 3.21.0

* Wed Sep 14 2022 Odilon Sousa <osousa@redhat.com> - 3.18.10-1
- Release python-pulpcore 3.18.10

* Wed Aug 03 2022 Zach Huntington-Meath <zhunting@redhat.com> - 3.18.6-1
- Release python-pulpcore 3.18.6

* Thu May 26 2022 Odilon Sousa <osousa@redhat.com> - 3.18.5-2
- Adding a sed to change redis on requirements.txt, from ~= to >=

* Wed May 25 2022 Odilon Sousa <osousa@redhat.com> - 3.18.5-1
- Release python-pulpcore 3.18.5

* Tue May 10 2022 Yanis Guenane <yguenane@redhat.com> - 3.18.4-4
- Obsolete the old Python 3.8 package for smooth upgrade

* Fri Apr 29 2022 Odilon Sousa <osousa@redhat.com> - 3.18.4-3
- Fixing pulpcore requirements for djangorestframework

* Thu Apr 28 2022 Odilon Sousa <osousa@redhat.com> - 3.18.4-2
- Fixing the requirement for url-normalize

* Wed Apr 27 2022 Odilon Sousa <osousa@redhat.com> - 3.18.4-1
- Release python-pulpcore 3.18.4

* Fri Apr 22 2022 Yanis Guenane <yguenane@redhat.com> - 3.17.3-2
- Build against python 3.9

* Tue Feb 08 2022 Odilon Sousa <osousa@redhat.com> - 3.17.3-1
- Release python-pulpcore 3.17.3

* Thu Dec 02 2021 Justin Sherrill <jsherril@redhat.com> 3.16.1-1
- update to 3.16.1

* Tue Nov 16 2021 Odilon Sousa <osousa@redhat.com> - 3.16.0-2
- Solving conflict with django-filter

* Mon Nov 15 2021 Odilon Sousa <osousa@redhat.com> - 3.16.0-1
- Release python-pulpcore 3.16.0

* Tue Oct 26 2021 Evgeni Golov - 3.15.2-4
- Also obsolete python3-pulpcore on EL7

* Wed Oct 20 2021 Evgeni Golov - 3.15.2-3
- Add provides for 'pulpcore'

* Wed Sep 29 2021 Evgeni Golov - 3.15.2-2
- Obsolete the old Python 3.6 package for smooth upgrade

* Wed Sep 08 2021 Evgeni Golov 3.15.2-1
- Update to 3.15.2

* Wed Aug 25 2021 Odilon Sousa <osousa@redhat.com> - 3.14.5-2
- Release python-pulpcore 3.14.5

* Wed Aug 25 2021 Odilon Sousa <osousa@redhat.com> - 3.14.5-1
- Release python-pulpcore 3.14.5

* Wed Aug 18 2021 Odilon Sousa <osousa@redhat.com> - 3.14.4-1
- Release python-pulpcore 3.14.4

* Mon Jul 26 2021 Justin Sherrill <jsherril@redhat.com> 3.14.3-1
- upgrade to 3.14.3

* Wed Jul 07 2021 Justin Sherrill <jsherril@redhat.com> 3.14.1-1
- update to 3.14.1

* Fri Jul 02 2021 Evgeni Golov - 3.14.0-1
- Release python-pulpcore 3.14.0

* Thu Jun 17 2021 Evgeni Golov - 3.13.0-2
- place the worker wrapper in libexec

* Fri Jun 11 2021 Evgeni Golov 3.13.0-1
- Update to 3.13.0

* Mon May 31 2021 Evgeni Golov - 3.11.2-1
- Release python-pulpcore 3.11.2

* Wed May 12 2021 Evgeni Golov 3.11.1-1
- Update to 3.11.1

* Wed Apr 28 2021 Justin Sherrill <jsherril@redhat.com> 3.11.0-2
- add patch for issue 8603

* Fri Mar 19 2021 Evgeni Golov 3.11.0-1
- Update to 3.11.0

* Wed Mar 03 2021 Brian Bouterse - 3.9.1-2
- Increase Pulp worker timeout to 300 seconds

* Fri Jan 22 2021 Evgeni Golov - 3.9.1-1
- Release python-pulpcore 3.9.1

* Mon Jan 11 2021 Evgeni Golov - 3.9.0-1
- Update to 3.9.0

* Mon Dec 21 2020 Evgeni Golov - 3.8.1-2
- Drop django-storages requirement, it was an oversight to add it

* Fri Dec 11 2020 Evgeni Golov 3.8.1-1
- Update to 3.8.1

* Tue Nov 03 2020 Evgeni Golov 3.7.3-1
- Update to 3.7.3

* Fri Oct 23 2020 Evgeni Golov - 3.7.2-1
- Release python-pulpcore 3.7.2

* Fri Oct 09 2020 Evgeni Golov - 3.7.1-3
- Bump dynaconf Requires to skip RCs

* Wed Oct 07 2020 Ewoud Kohl van Wijngaarden <ewoud@kohlvanwijngaarden.nl> - 3.7.1-2
- Add libexec wrappers for gunicorn and rq

* Wed Sep 30 2020 Evgeni Golov 3.7.1-1
- Update to 3.7.1

* Mon Sep 07 2020 Evgeni Golov 3.6.3-1
- Update to 3.6.3

* Thu Sep 03 2020 Justin Sherrill <jsherril@redhat.com> 3.6.2-2
- add missing jinja2 dep

* Thu Sep 03 2020 Evgeni Golov 3.6.2-1
- Update to 3.6.2

* Tue Aug 25 2020 Evgeni Golov 3.6.0-1
- Update to 3.6.0

* Thu Jun 04 2020 Evgeni Golov 3.4.1-1
- Update to 3.4.1

* Fri May 08 2020 Evgeni Golov 3.3.1-1
- Update to 3.3.1

* Tue Apr 28 2020 Evgeni Golov 3.3.0-1
- Update to 3.3.0

* Wed Mar 18 2020 Samir Jha 3.2.1-1
- Update to 3.2.1

* Fri Feb 28 2020 Zach Huntington-Meath <zhunting@redhat.com> - 3.0.1-2
- Bump release to build for el8

* Fri Jan 17 2020 Evgeni Golov 3.0.1-1
- Update to 3.0.1

* Fri Dec 13 2019 Evgeni Golov 3.0.0-1
- Update to 3.0.0

* Mon Nov 18 2019 Evgeni Golov - 3.0.0rc8-1
- Initial package.
