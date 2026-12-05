Name:    zsh-autosuggestions
Version: 0.7.1
Release: 5%{?dist}

Summary: Fish-like autosuggestions for zsh
License: MIT
URL:     https://github.com/zsh-users/zsh-autosuggestions
Source0: https://github.com/zsh-users/%{name}/archive/v%{version}/%{name}-%{version}.tar.gz

BuildArch: noarch

BuildRequires: make
BuildRequires: zsh

Requires: zsh

%description
This package provides autosuggestions for the shell zsh. It suggests commands
as you type based on history and completions.

%prep
%autosetup
%build
make

%install
install -D --preserve-timestamps --target-directory=%{buildroot}%{_datadir}/%{name} %{name}.zsh

%check

%files
%doc CHANGELOG.md README.md
%license LICENSE
%{_datadir}/%{name}

%changelog
* Sat Dec 05 2026 GuinuxBR <guinuxbr@gmail.com> - 0.7.1-5
- https://github.com/zsh-users/zsh-autosuggestions/releases/tag/v0.7.1
