Summary:	Library for creating simple diagrams
Summary(pl.UTF-8):	Biblioteka do tworzenia prostych diagramów
Name:		aqdiagram
Version:	0.1.5
Release:	1
License:	LGPL v2.1
Group:		Libraries
#Source0Download: https://gitea.aqbanking.de/martin/aqdiagram
Source0:	https://gitea.aqbanking.de/martin/aqdiagram/releases/download/v%{version}/%{name}-%{version}.tar.gz
# Source0-md5:	2d896c395dc0ecefa98a47160f3445ea
Patch0:		%{name}-libdir.patch
URL:		https://gitea.aqbanking.de/martin/aqdiagram
BuildRequires:	cairo-devel
BuildRequires:	gcc >= 6:3.2
BuildRequires:	gettext-tools
BuildRequires:	gwenhywfar-devel >= 5.5.1.1
BuildRequires:	gwenhywfar-gwenbuild >= 5.9.0
BuildRequires:	pkgconfig
Requires:	gwenhywfar >= 5.5.1.1
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
AqDiagram is a library for creating simple diagrams.

%description -l pl.UTF-8
AqDiagram to biblioteka do tworzenia prostych diagramów.

%package devel
Summary:	Header files for AqDiagram library
Summary(pl.UTF-8):	Pliki nagłówkowe biblioteki AqDiagram
Group:		Development/Libraries
Requires:	gwenhywfar-devel >= 5.5.1.1

%description devel
Header files for AqDiagram library.

%description devel -l pl.UTF-8
Pliki nagłówkowe biblioteki AqDiagram.

%prep
%setup -q
%patch -P0 -p1

# wrong substituted values, avoid using by mistake
%{__rm} aqdiagram.pc

%build
install -d build
cd build
gwbuild -s .. \
	-OCFLAGS="%{rpmcflags}" \
	-DCPPFLAGS="%{rpmcppflags}" \
	-OCXXFLAGS="%{rpmcxxflags}" \
	-OLDFLAGS="%{rpmldflags}" \
	-Oprefix=%{_prefix} \
	-Olibdir=%{_libdir}

gwbuild -p

gwbuild -Btm2builder

gwbuild %{?_smp_mflags}

%install
rm -rf $RPM_BUILD_ROOT

cd build
DESTDIR=$RPM_BUILD_ROOT \
gwbuild -i

# missing in stall
ln -sf $(basename $RPM_BUILD_ROOT%{_libdir}/libaqdiagram.so.*.*.*) $RPM_BUILD_ROOT%{_libdir}/libaqdiagram.so

%clean
rm -rf $RPM_BUILD_ROOT

%post	-p /sbin/ldconfig
%postun	-p /sbin/ldconfig

%files
%defattr(644,root,root,755)
%{_libdir}/libaqdiagram.so.*.*.*
%ghost %{_libdir}/libaqdiagram.so.0

%files devel
%defattr(644,root,root,755)
%{_libdir}/libaqdiagram.so
%{_includedir}/aqdiagram
%{_pkgconfigdir}/aqdiagram.pc
