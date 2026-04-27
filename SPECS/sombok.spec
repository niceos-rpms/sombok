Name:           sombok
Version:        2.4.0
Release:        1%{?dist}
Summary:        Unicode text segmentation library
Summary(ru):    Библиотека сегментации текста Unicode

License:        (GPL-1.0-or-later OR Artistic-1.0-Perl) AND (GPL-2.0-or-later OR Artistic-1.0-Perl)
URL:            http://sf.net/projects/linefold/
Source0:        https://github.com/hatukanezumi/%{name}/archive/%{name}-%{version}.tar.gz
# RU: Multilib-безопасный wrapper для заголовка.
# EN: Multilib-safe wrapper for the header.
Source1:        %{name}.h

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  autoconf
BuildRequires:  automake
BuildRequires:  gcc
BuildRequires:  libthai-devel
BuildRequires:  libtool
BuildRequires:  make

%description
Sombok implements the Unicode Line Breaking Algorithm (UAX #14) and the default
Grapheme Cluster segmentation (UAX #29). It can consider East Asian Width
properties (UAX #11) when determining line break positions.

%description -l ru
Sombok реализует алгоритм переноса строк Unicode (UAX #14) и «стандартную»
сегментацию графемных кластеров (UAX #29). При определении позиций переноса
может учитывать свойства East Asian Width (UAX #11).

%package        devel
Summary:        Development files for %{name}
Summary(ru):    Файлы разработки для %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Requires:       pkgconfig

%description -n %{name}-devel
The %{name}-devel package contains headers, pkg-config file, and linker
symlinks for developing applications that use %{name}.

%description -l ru -n %{name}-devel
Пакет %{name}-devel содержит заголовки, файл pkg-config и ссылки для линковщика
для разработки приложений, использующих %{name}.

%prep
%autosetup -n %{name}-%{name}-%{version}

%build
autoreconf -vif
%configure --disable-static
%make_build

%install
rm -rf doc/html/search
%make_install

find %{buildroot} -type f -name '*.la' -delete

# RU: Upstream ставит заголовок sombok.h; для multilib переименовываем его в arch-суффикс,
# RU: а затем ставим wrapper-заголовок из Fedora как sombok.h.
# EN: Upstream installs sombok.h; for multilib we rename it to an arch-suffixed header,
# EN: then install the Fedora wrapper header as sombok.h.
mv %{buildroot}%{_includedir}/sombok.h %{buildroot}%{_includedir}/sombok-%{_arch}.h
install -p -m 0644 %{SOURCE1} %{buildroot}%{_includedir}/sombok.h

%ldconfig_scriptlets

%files
%license COPYING
%doc AUTHORS ChangeLog ChangeLog.REL1 NEWS README README.ja_JP
%{_libdir}/libsombok.so.*

%files -n %{name}-devel
%doc /usr/share/doc/%{name}/*
%{_includedir}/sombok*.h
%{_libdir}/libsombok.so
%{_libdir}/pkgconfig/sombok.pc

%changelog
* Mon Jan 12 2026 NiceOS Team <niceos@ncsgp.ru> - 2.4.0-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
