%global tl_name pennstander-otf
%global tl_revision 79461

Name:		texlive-%{tl_name}
Epoch:		1
Version:	0.4.1
Release:	%{tl_revision}.1
Summary:	OpenType versions of the pennstander fonts (with math support)
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/fonts/pennstander-otf
License:	ofl lppl1.3
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/pennstander-otf.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/pennstander-otf.doc.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
This bundle provides OpenType versions Pennstander fonts designed by
Julius Ross. It is usable with LuaTeX or XeTeX engines only.

