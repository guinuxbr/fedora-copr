Name:    zsh-syntax-highlighting
Version: 0.8.0
Release: 8%{?dist}

Summary: Fish shell like syntax highlighting for Zsh
License: BSD-3-Clause
URL:     https://github.com/zsh-users/zsh-syntax-highlighting
Source0: https://github.com/zsh-users/%{name}/archive/%{version}.tar.gz#/%{name}-%{version}.tar.gz

BuildArch: noarch

BuildRequires: make
BuildRequires: zsh

Requires: zsh

%description
This package provides syntax highlighting for the shell zsh. It enables
highlighting of commands whilst they are typed at a zsh prompt into an
interactive terminal. This helps in reviewing commands before running them,
particularly in catching syntax errors.

%prep
%autosetup
%build
make

%install
make install DESTDIR=%{buildroot} PREFIX=%{_prefix}
rm %{buildroot}/%{_docdir}/%{name}/COPYING.md
install -p -m 0644 INSTALL.md %{buildroot}/%{_docdir}/%{name}/

%check
#make test
#make perf

%files
%license COPYING.md
%{_docdir}/%{name}
%{_datadir}/%{name}

%changelog
* Sat Dec 05 2026 GuinuxBR <guinuxbr@gmail.com> - 0.8.0-8
- https://github.com/zsh-users/zsh-syntax-highlighting/releases/tag/0.8.0
