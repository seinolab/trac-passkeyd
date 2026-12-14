Name:           trac-passkeyd
Version:        1.6
Release:        1%{?dist}
Summary:        Passkey authentication plugin for Trac using passkeyd

License:        BSD-3-Clause
URL:            https://github.com/seinolab/trac-passkeyd
Source0:        %{name}-%{version}.tar.gz

BuildArch:      noarch

BuildRequires:  python3-devel
BuildRequires:  pyproject-rpm-macros
BuildRequires:  python3dist(setuptools)
BuildRequires:  python3dist(trac)

%description
A Trac plugin that integrates with passkeyd to provide passkey
authentication directly from Trac login links without navigating
to a separate sign-in page.

The plugin delegates authentication to passkeyd and uses Trac's
native session management.

%prep
%autosetup

%generate_buildrequires
%pyproject_buildrequires

%build
%pyproject_wheel

%install
%pyproject_install
%pyproject_save_files -l trac_passkeyd

%check
%pyproject_check_import

%files -f %{pyproject_files}

%changelog
* Tue Dec 15 2026 Takahiro Seino - 1.6-1
- Initial package
