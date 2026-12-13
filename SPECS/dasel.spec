%define debug_package %{nil}

%global gh_user TomWright

Name:           dasel
Version:        3.12.1
Release:        1%{?dist}
Summary:        Select, put and delete data from JSON, TOML, YAML, XML and CSV files with a single tool
Group:          Applications/System
License:        MIT
URL:            https://daseldocs.tomwright.me/
Source:         https://github.com/%{gh_user}/%{name}/archive/refs/tags/v%{version}.tar.gz
BuildRequires:  git golang

%description
Say good bye to learning new tools just to work with a different data format.
Dasel uses a standard selector syntax no matter the data format. This means
that once you learn how to use dasel you immediately have the ability to
query/modify any of the supported data types without any additional tools
or effort.

%prep
%setup -q -n %{name}-%{version}

%build
go build \
	-o "%{_builddir}/bin/%{name}" \
	./cmd/%{name}

%install
install -Dm0755 %{_builddir}/bin/%{name} %{buildroot}%{_bindir}/%{name}

%files
%{_bindir}/%{name}

%changelog
* Mon Dec 14 2026 Jamie Curnow <jc@jc21.com> 3.12.1-1
- https://github.com/TomWright/dasel/releases/tag/v3.12.1

* Thu Dec 10 2026 Jamie Curnow <jc@jc21.com> 3.12.0-1
- https://github.com/TomWright/dasel/releases/tag/v3.12.0

* Mon Jun 29 2026 Jamie Curnow <jc@jc21.com> 3.11.2-1
- https://github.com/TomWright/dasel/releases/tag/v3.11.2

* Sun Jun 21 2026 Jamie Curnow <jc@jc21.com> 3.11.1-1
- https://github.com/TomWright/dasel/releases/tag/v3.11.1

* Wed May 20 2026 Jamie Curnow <jc@jc21.com> 3.11.0-1
- https://github.com/TomWright/dasel/releases/tag/v3.11.0

* Thu May 14 2026 Jamie Curnow <jc@jc21.com> 3.10.1-1
- https://github.com/TomWright/dasel/releases/tag/v3.10.1

* Fri May 1 2026 Jamie Curnow <jc@jc21.com> 3.8.1-1
- https://github.com/TomWright/dasel/releases/tag/v3.8.1

* Sun Apr 26 2026 Jamie Curnow <jc@jc21.com> 3.8.0-1
- https://github.com/TomWright/dasel/releases/tag/v3.8.0

* Tue Mar 31 2026 Jamie Curnow <jc@jc21.com> 3.4.1-1
- https://github.com/TomWright/dasel/releases/tag/v3.4.1

* Fri Mar 20 2026 Jamie Curnow <jc@jc21.com> 3.4.0-1
- https://github.com/TomWright/dasel/releases/tag/v3.4.0

* Thu Mar 19 2026 Jamie Curnow <jc@jc21.com> 3.3.2-1
- https://github.com/TomWright/dasel/releases/tag/v3.3.2

* Fri Feb 27 2026 Jamie Curnow <jc@jc21.com> 3.3.1-1
- https://github.com/TomWright/dasel/releases/tag/v3.3.1

* Thu Feb 26 2026 Jamie Curnow <jc@jc21.com> 3.3.0-1
- https://github.com/TomWright/dasel/releases/tag/v3.3.0

* Tue Feb 24 2026 Jamie Curnow <jc@jc21.com> 3.2.3-1
- https://github.com/TomWright/dasel/releases/tag/v3.2.3

* Sun Feb 15 2026 Jamie Curnow <jc@jc21.com> 3.2.2-1
- https://github.com/TomWright/dasel/releases/tag/v3.2.2

* Tue Jan 6 2026 Jamie Curnow <jc@jc21.com> 3.2.1-1
- https://github.com/TomWright/dasel/releases/tag/v3.2.1

* Fri Dec 27 2025 Jamie Curnow <jc@jc21.com> 3.2.0-1
- https://github.com/TomWright/dasel/releases/tag/v3.2.0

* Fri Dec 19 2025 Jamie Curnow <jc@jc21.com> 3.1.4-1
- https://github.com/TomWright/dasel/releases/tag/v3.1.4

* Tue Jun 25 2024 Jamie Curnow <jc@jc21.com> 2.7.0-1
- https://github.com/TomWright/dasel/releases/tag/v2.7.0

* Wed Jun 21 2023 Jamie Curnow <jc@jc21.com> 2.3.4-1
- https://github.com/TomWright/dasel/releases/tag/v2.3.4
