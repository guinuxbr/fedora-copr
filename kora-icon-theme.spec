Name: kora-icon-theme
Version: 2.0.6
Release: 1%{?dist}
Summary: Kora is an SVG icon theme with lots of new icons for GNU/Linux operating systems.
License: GPL-3.0-only
URL: https://github.com/bikass/kora
Source0: %{url}/archive/refs/tags/v%{version}.tar.gz
BuildArch: noarch
BuildRequires: fdupes

%description
Kora is an SVG icon theme with lots of new icons for GNU/Linux operating systems.

%prep
%setup -q -n kora-%{version}

%build
# Nothing to do here

%install
# Delete useless files from source folder
rm -f "kora/create-new-icon-theme.cache.sh"
rm -f "kora/icon-theme.cache"
rm -f "kora-pgrey/create-new-icon-theme.cache.sh"
rm -f "kora-pgrey/icon-theme.cache"

# Install icons
mkdir -p %{buildroot}/usr/share/icons
cp -dr --no-preserve=mode "kora" %{buildroot}/usr/share/icons/kora
cp -dr --no-preserve=mode "kora-pgrey" %{buildroot}/usr/share/icons/kora-pgrey

# Deduplicate installed icons
%fdupes %{buildroot}/usr/share/icons

%files
%doc README.md
%license LICENSE
/usr/share/icons/kora
/usr/share/icons/kora-pgrey

%changelog
* Sat Dec 05 2026 GuinuxBR <guinuxbr@gmail.com> - 2.0.6-1
- https://github.com/bikass/kora/releases/tag/v2.0.6

* Mon Jun 22 2026 GuinuxBR <guinuxbr@gmail.com> - 2.0.4
- https://github.com/bikass/kora/releases/tag/v2.0.4

* Mon May 26 2025 GuinuxBR <guinuxbr@gmail.com> - 1.6.5
- https://github.com/bikass/kora/releases/tag/v1.6.5

* Tue Dec 03 2024 GuinuxBR <guinuxbr@gmail.com> - 1.6.2
- https://github.com/bikass/kora/releases/tag/v1.6.2

* Fri May 10 2024 GuinuxBR <guinuxbr@gmail.com> - 1.6.1
- Initial release
