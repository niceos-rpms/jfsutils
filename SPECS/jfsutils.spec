Name:           jfsutils
Version:        1.1.15
Release:        1%{?dist}
Summary:        Utilities for the JFS filesystem
Summary(ru):    Утилиты для работы с файловой системой JFS

License:        GPL-2.0-only
URL:            https://jfs.sourceforge.net/
Source0:        https://jfs.sourceforge.net/project/pub/jfsutils-%{version}.tar.gz
Patch0:         https://www.linuxfromscratch.org/patches/blfs/12.2/jfsutils-1.1.15-gcc10_fix-1.patch

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

%description
jfsutils is a set of utilities for working with the JFS (Journaled File System).
It includes tools to create, check, and repair JFS filesystems and is intended
for administration and maintenance of JFS volumes.

%description -l ru
jfsutils — набор утилит для работы с файловой системой JFS (Journaled File System).
Включает инструменты для создания, проверки и восстановления файловых систем JFS и
предназначен для администрирования и обслуживания томов JFS.

%prep
%autosetup -p1
sed -i "/unistd.h/a#include <sys/types.h>" fscklog/extract.c
sed -i "/ioctl.h/a#include <sys/sysmacros.h>" libfs/devices.c

%build
%global optflags %(echo %optflags | sed 's/-Werror=format-security//')
%configure
%make_build

%install
%make_install

%files
%license COPYING
%doc README
/usr/sbin/*
/usr/share/man/man8/*

%changelog
* Fri Jan 09 2026 NiceOS Team <niceos@ncsgp.ru> - 1.1.15-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
