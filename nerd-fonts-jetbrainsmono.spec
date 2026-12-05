Name: nerd-fonts-jetbrainsmono
Version: 3.5.1
Release: 1%{?dist}
Summary: Nerd Fonts patched JetBrainsMono font
License: OFL-1.1
Group: Fonts
URL: https://github.com/ryanoasis/nerd-fonts
Source0: %{url}/releases/download/v%{version}/JetBrainsMono.tar.xz
BuildArch: noarch

%define fontdir /usr/share/fonts/%{name}

%description
Nerd Fonts patched JetBrainsMono font.

Nerd Fonts patches developer-focused fonts with a high number of glyphs (icons) from popular fonts like Font Awesome, Devicons, Octicons, etc.

%prep
%setup -c

%install
install -m 0644 -D -t %{buildroot}%{fontdir} *.ttf

%files
%{fontdir}/*.ttf
%license OFL.txt
%doc README.md

%changelog
* Sat Dec 05 2026 GuinuxBR <guinuxbr@gmail.com> - 3.5.1-1
- https://github.com/ryanoasis/nerd-fonts/releases/tag/v3.5.1

* Thu Aug 06 2026 GuinuxBR <guinuxbr@gmail.com> - 3.5.0
- https://github.com/ryanoasis/nerd-fonts/releases/tag/v3.5.0

* Mon Jun 22 2026 GuinuxBR <guinuxbr@gmail.com> - 3.4.0
- https://github.com/ryanoasis/nerd-fonts/releases/tag/v3.4.0
