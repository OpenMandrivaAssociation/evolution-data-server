%define api_version 1.2
%define ui_api_version 3.0
%define ecal_api 2.0
%define edata_api 2.0
%define edata4_api 1.0
%define dir_version %(echo %{version} | awk -F. '{print $1"."$2 + $2 % 2}')

%define camelmajor 68
%define camel_libname %mklibname camel
%define oldcamel_libname %mklibname camel 1.2 66

%define ebookmajor 21
%define ebook_libname %mklibname ebook
%define oldebook_libname %mklibname ebook 1.2 21

%define ecalmajor 3
%define ecal_libname %mklibname ecal
%define oldecal_libname %mklibname ecal 2.0 3

%define edatabookmajor 27
%define edatabook_libname %mklibname edata-book
%define oldedatabook_libname %mklibname edata-book 1.2 27

%define ebook_contactsmajor 5
%define ebook_contacts_libname %mklibname ebook-contacts
%define oldebook_contacts_libname %mklibname ebook-contacts 1.2 4

%define edatacalmajor 2
%define edatacal_libname %mklibname edata-cal
%define oldedatacal_libname %mklibname edata-cal 1.2 2

%define edataservermajor 28
%define edataserver_libname %mklibname edataserver
%define oldedataserver_libname %mklibname edataserver 1.2 27
%define edataserver_libnamedev %mklibname -d edataserver %{api_version}

%define edataserveruimajor 4
%define edataserverui_libname %mklibname edataserverui
%define oldedataserverui_libname %mklibname edataserverui 1.2 4

%define ebackendmajor 11
%define ebackend_libname %mklibname ebackend
%define oldebackend_libname %mklibname ebackend 1.2 11

%define gi_major 1.2
%define girname %mklibname %{name}-gir %{gi_major}

#----
%define edataserverui4major 0
%define edataserverui4_libname %mklibname edataserverui4_ %{edata4_api} %{edataserverui4major}
%define oldedataserverui4_libname %mklibname edataserverui4_ 1.0 0
%define edataserverui4_girname %mklibname edataserverui4-gir %{edata4_api}

%define url_ver	%(echo %{version}|cut -d. -f1,2)

%define _disable_rebuild_configure 1
%define __noautoreq '^devel\\(libedbus-private'
# allow private lib path to remain
%define _cmake_skip_rpath %nil

Name:		evolution-data-server
Summary:	Evolution Data Server
Version:	3.62.2
Release:	2
License:	LGPLv2+
Group:		System/Libraries
Source0:	https://download.gnome.org/sources/evolution-data-server/%{url_ver}/%{name}-%{version}.tar.xz
URL:		https://gitlab.gnome.org/GNOME/evolution/-/wikis/home
#Patch0:		sqlite-fix.patch

BuildRequires:	bison
BuildRequires:	cmake
BuildRequires:	db-devel
BuildRequires:	gettext
BuildRequires:	gnome-common
BuildRequires:	gperf
BuildRequires:	gtk-doc
BuildRequires:	intltool
BuildRequires:	pkgconfig(ldap)
BuildRequires:	pkgconfig(krb5)
BuildRequires:	pkgconfig(harfbuzz-gobject)
BuildRequires:	pkgconfig(gio-2.0) >= 2.30
BuildRequires:	pkgconfig(gtk+-3.0) >= 3.2
BuildRequires:	pkgconfig(gmodule-2.0) >= 2.30
BuildRequires:	pkgconfig(libical-glib)
BuildRequires:	pkgconfig(libxml-2.0) >= 2.15.2
BuildRequires:	pkgconfig(libsoup-3.0)
BuildRequires:	pkgconfig(libgdata) >= 0.10.0
BuildRequires:	pkgconfig(goa-1.0) >= 3.1.1
BuildRequires:	pkgconfig(nspr)
BuildRequires:	pkgconfig(nss)
BuildRequires:	pkgconfig(gweather4)
BuildRequires:	pkgconfig(sqlite3) >= 3.5
BuildRequires:	pkgconfig(libical) >= 2.0
BuildRequires:	pkgconfig(oauth) >= 0.9.4
BuildRequires:	pkgconfig(gcr-base-3)
BuildRequires:	pkgconfig(libsecret-unstable)
BuildRequires:	pkgconfig(libaccounts-glib)
BuildRequires:	pkgconfig(libsignon-glib)
BuildRequires:  pkgconfig(libcanberra-gtk3)
BuildRequires:	vala-tools
BuildRequires:  gobject-introspection-devel
BuildRequires:	pkgconfig(webkit2gtk-4.1)
BuildRequires:	pkgconfig(webkitgtk-6.0)
BuildRequires:	pkgconfig(ss)

BuildRequires: locales-extra-charsets

%description
Evolution Data Server provides a central location for your addressbook
and calendar in the gnome desktop.

%package -n %{camel_libname}
Summary:	Shared libraries for using Evolution Data Server
Group:		System/Libraries
Requires:	%{name} >= %{version}-%{release}
Obsoletes: %{oldcamel_libname} < %{version}-%{release}
Obsoletes: %{_lib}camel1.2_62
Obsoletes: %{_lib}camel1.2_63
Obsoletes: %{_lib}camel1.2_64
Obsoletes: %{_lib}camel1.2_65
Obsoletes: %{_lib}camel1.2_66
Obsoletes: %{_lib}camel1.2_67
Obsoletes: %{_lib}camel < %{version}-%{release}
# (cg) Obsolete old non-conformant libname
Obsoletes:	%{mklibname camel 38}
%rename %{oldcamel_libname}

%description -n %{camel_libname}
Evolution Data Server provides a central location for your addressbook
and calendar in the gnome desktop.

%package -n %{ebook_libname}
Summary:	Shared libraries for using Evolution Data Server
Group:		System/Libraries
Requires:	%{name} >= %{version}-%{release}
# (cg) Obsolete old non-conformant libname
Obsoletes:	%{mklibname ebook 14}
Obsoletes:	lib64ebook1.2_20
%rename %{oldebook_libname}

%description -n %{ebook_libname}
Evolution Data Server provides a central location for your addressbook
and calendar in the gnome desktop.

%package -n %{ecal_libname}
Summary:	Shared libraries for using Evolution Data Server
Group:		System/Libraries
Requires:	%{name} >= %{version}-%{release}
# (cg) Obsolete old non-conformant libname
Obsoletes:	%{mklibname ecal 15}
Obsoletes: %{_lib}ecal2.0_1
Obsoletes: %{_lib}ecal2.0_2
Obsoletes: %{_lib}ecal2.0_3
%rename %{oldecal_libname}

%description -n %{ecal_libname}
Evolution Data Server provides a central location for your addressbook
and calendar in the gnome desktop.

%package -n %{ebook_contacts_libname}
Summary:	Shared libraries for using Evolution Data Server
Group:		System/Libraries
Requires:	%{name} >= %{version}-%{release}
Obsoletes: %{ebook_contacts_libname} < %{version}-%{release}
%rename %{oldebook_contacts_libname}
Obsoletes: %{_lib}ebook-contacts1.2_5
Obsoletes: %{_lib}ebook-contacts1.2_4
Obsoletes: %{_lib}ebook-contacts1.2_3
Obsoletes: %{_lib}ebook-contacts1.2_2
Obsoletes: %{_lib}ebook-contacts1.2_1
Obsoletes: %{_lib}ebook-contacts1.2_0

%description -n %{ebook_contacts_libname}
Evolution Data Server provides a central location for your addressbook
and calendar in the gnome desktop.

%package -n %{edatabook_libname}
Summary:	Shared libraries for using Evolution Data Server
Group:		System/Libraries
Requires:	%{name} >= %{version}-%{release}
# (cg) Obsolete old non-conformant libname
Obsoletes:	%{mklibname edata-book 15}
Obsoletes:	%{_lib}edata-book1.2_26
Obsoletes:	%{_lib}edata-book1.2_27
%rename %{oldedatabook_libname}

%description -n %{edatabook_libname}
Evolution Data Server provides a central location for your addressbook
and calendar in the gnome desktop.

%package -n %{edatacal_libname}
Summary:	Shared libraries for using Evolution Data Server
Group:		System/Libraries
Requires:	%{name} >= %{version}-%{release}
# (cg) Obsolete old non-conformant libname
Obsoletes:	%{mklibname edata-cal 18}
Obsoletes:	%{_lib}edata-cal1.2_1
Obsoletes:	%{_lib}edata-cal1.2_2
%rename	%{oldedatacal_libname}

%description -n %{edatacal_libname}
Evolution Data Server provides a central location for your addressbook
and calendar in the gnome desktop.

%package -n %{edataserver_libname}
Summary:	Shared libraries for using Evolution Data Server
Group:		System/Libraries
Requires:	%{name} >= %{version}-%{release}
# (cg) Obsolete old non-conformant libname
Obsoletes:	%{mklibname edataserver 17}
Obsoletes:	%{_lib}edataserver1.2_26
Obsoletes:	%{_lib}edataserver1.2_27
Requires:	gsettings-desktop-schemas
%rename %{oldedataserver_libname}

%description -n %{edataserver_libname}
Evolution Data Server provides a central location for your addressbook
and calendar in the gnome desktop.

%package -n %{edataserverui_libname}
Summary:	Shared libraries for using Evolution Data Server
Group:		System/Libraries
Requires:	%{name} >= %{version}-%{release}
Obsoletes:	%{_lib}edataserverui1.2_4
%rename %{oldedataserverui_libname}

%description -n %{edataserverui_libname}
Evolution Data Server provides a central location for your addressbook
and calendar in the gnome desktop.

%package -n %{ebackend_libname}
Summary:	Shared libraries for using Evolution Data Server
Group:		System/Libraries
Requires:	%{name} >= %{version}-%{release}
# (cg) Obsolete old non-conformant libname
Obsoletes:	%{mklibname ebackend 4}
Obsoletes:	%{_lib}ebackend1.2_10
Obsoletes:	%{_lib}ebackend1.2_11
%rename %{oldebackend_libname}

%description -n %{ebackend_libname}
Evolution Data Server provides a central location for your addressbook
and calendar in the gnome desktop.

%package -n %{edataserver_libnamedev}
Summary:	Libraries and include files for using Evolution Data Server
Group:		Development/GNOME and GTK+
Requires:	%{name} = %{version}
Requires: %camel_libname = %version
Requires: %ebook_libname = %version
Requires: %ecal_libname = %version
Requires: %edatabook_libname = %version
Requires: %edatacal_libname = %version
Requires: %edataserver_libname = %version
Requires: %edataserverui_libname = %version
Requires: %ebackend_libname = %version
Requires:       %{edataserverui_libname} = %{version}
Requires:       %{edataserverui4_girname} = %{version}
Provides:	lib%{name}-devel = %{version}-%{release}
Provides:	%{name}-devel = %{version}-%{release}
Provides:	libedataserver-devel = %version-%release
# (cg) Obsolete old non-conformant devel name
Obsoletes:	%{mklibname -d edataserver}

%description -n %{edataserver_libnamedev}
Evolution Data Server provides a central location for your addressbook
and calendar in the gnome desktop.

%package -n %{girname}
Summary:        GObject Introspection interface description for %name
Group:          System/Libraries

%description -n %{girname}
GObject Introspection interface description for %name.

%package -n %{edataserverui4_libname}
Summary:        Shared libraries for using Evolution Data Server
Group:          System/Libraries
Requires:       %{name} >= %{version}-%{release}
Obsoletes:	%{_lib}edataserverui1.2_3
%rename %{oldedataserverui4_libname}

%description -n %{edataserverui4_libname}
Evolution Data Server provides a central location for your addressbook
and calendar in the gnome desktop.

%package -n %{edataserverui4_girname}
Summary:        GObject Introspection interface description for EDataServerUI4
Group:          System/Libraries

%description -n %{edataserverui4_girname}
GObject Introspection interface description for EDataServerUI4.

%prep
%autosetup -p1

%build
%cmake -DENABLE_VALA_BINDINGS=1 -DENABLE_INTROSPECTION=ON -DENABLE_UOA=OFF -DWITH_LIBDB=%{_prefix} \
	-DCMAKE_INSTALL_LIBDIR:PATH=%{_libdir} \
	-DLIB_INSTALL_DIR:PATH=%{_libdir} \
	-DWITH_GWEATHER4=ON
%make_build

%install
%make_install -C build

# remove libtool archives for importers and the like
find $RPM_BUILD_ROOT/%{_libdir} -name '*.la' -delete

# give the libraries some executable bits
find $RPM_BUILD_ROOT -name '*.so.*' -exec chmod +x {} \;

%find_lang %{name}

%files -f %{name}.lang
%doc COPYING NEWS
%{_libdir}/%{name}/
%{_libexecdir}/camel-gpg-photo-saver
%{_libexecdir}/camel-index-control-%{api_version}
%{_libexecdir}/evolution-addressbook-factory
%{_libexecdir}/evolution-calendar-factory
%{_libexecdir}/evolution-addressbook-factory-subprocess
%{_libexecdir}/evolution-calendar-factory-subprocess
%{_libexecdir}/evolution-source-registry
%{_libexecdir}/evolution-user-prompter
%{_libexecdir}/evolution-data-server
%{_prefix}/lib/systemd/user
%{_sysconfdir}/xdg/autostart/org.gnome.Evolution-alarm-notify.desktop
%{_datadir}/applications/org.gnome.Evolution-alarm-notify.desktop
%{_datadir}/applications/org.gnome.evolution-data-server.OAuth2-handler.desktop

%attr(2755,root,mail) %{_libexecdir}/camel-lock-helper-%{api_version}
%{_datadir}/%{name}
%{_datadir}/dbus-1/services/org.gnome.evolution.dataserver.AddressBook*.service
%{_datadir}/dbus-1/services/org.gnome.evolution.dataserver.Calendar*.service
%{_datadir}/dbus-1/services/org.gnome.evolution.dataserver.Sources*.service
%{_datadir}/dbus-1/services/org.gnome.evolution.dataserver.UserPrompter*.service
%{_datadir}/GConf/gsettings/*
%{_datadir}/glib-2.0/schemas/*.xml
%{_datadir}/pixmaps/%{name}
%{_iconsdir}/hicolor/scalable/apps/org.gnome.Evolution-alarm-notify.svg

%files -n %{camel_libname}
%{_libdir}/libcamel-%{api_version}.so.%{camelmajor}*

%files -n %{ebook_libname}
%{_libdir}/libebook-%{api_version}.so.%{ebookmajor}*

%files -n %{ecal_libname}
%{_libdir}/libecal-%{ecal_api}.so.%{ecalmajor}*

%files -n %{ebook_contacts_libname}
%{_libdir}/libebook-contacts-%{api_version}.so.%{ebook_contactsmajor}*

%files -n %{edatabook_libname}
%{_libdir}/libedata-book-%{api_version}.so.%{edatabookmajor}*

%files -n %{edatacal_libname}
%{_libdir}/libedata-cal-%{edata_api}.so.%{edatacalmajor}*

%files -n %{edataserver_libname}
%{_libdir}/libedataserver-%{api_version}.so.%{edataservermajor}*

%files -n %{edataserverui_libname}
%{_libdir}/libedataserverui-%{api_version}.so.%{edataserveruimajor}*

%files -n %{girname}
%{_libdir}/girepository-1.0/Camel-%{gi_major}.typelib
%{_libdir}/girepository-1.0/EDataServer-%{gi_major}.typelib
%{_libdir}/girepository-1.0/EDataServerUI-%{gi_major}.typelib
%{_libdir}/girepository-1.0/EBook-%{gi_major}.typelib
%{_libdir}/girepository-1.0/EBookContacts-%{gi_major}.typelib
%{_libdir}/girepository-1.0/EBackend-1.2.typelib
%{_libdir}/girepository-1.0/ECal-2.0.typelib
%{_libdir}/girepository-1.0/EDataBook-1.2.typelib
%{_libdir}/girepository-1.0/EDataCal-2.0.typelib

%files -n %{ebackend_libname}
%{_libdir}/libebackend-%{api_version}.so.%{ebackendmajor}*

%files -n %{edataserverui4_libname}
%{_libdir}/libedataserverui4-%{edata4_api}.so.%{edataserverui4major}{,.*}
 
%files -n %{edataserverui4_girname}
%{_libdir}/girepository-1.0/EDataServerUI4-%{edata4_api}.typelib

%files -n %{edataserver_libnamedev}
%{_includedir}/%{name}
%{_libdir}/pkgconfig/*
%{_libdir}/*.so
%{_datadir}/gir-1.0/Camel-%{gi_major}.gir
%{_datadir}/gir-1.0/EBackend-1.2.gir
%{_datadir}/gir-1.0/EDataServer-%{gi_major}.gir
%{_datadir}/gir-1.0/EDataServerUI-%{gi_major}.gir
%{_datadir}/gir-1.0/EBook-%{gi_major}.gir
%{_datadir}/gir-1.0/EBookContacts-%{gi_major}.gir
%{_datadir}/gir-1.0/ECal-2.0.gir
%{_datadir}/gir-1.0/EDataBook-1.2.gir
%{_datadir}/gir-1.0/EDataCal-2.0.gir
%{_datadir}/vala/vapi/camel-1.2.deps
%{_datadir}/vala/vapi/camel-1.2.vapi
%{_datadir}/vala/vapi/libebackend-%{gi_major}.deps
%{_datadir}/vala/vapi/libebackend-%{gi_major}.vapi
%{_datadir}/vala/vapi/libebook-1.2.deps
%{_datadir}/vala/vapi/libebook-1.2.vapi
%{_datadir}/vala/vapi/libebook-contacts-1.2.deps
%{_datadir}/vala/vapi/libebook-contacts-1.2.vapi
%{_datadir}/vala/vapi/libecal-2.0.deps
%{_datadir}/vala/vapi/libecal-2.0.vapi
%{_datadir}/vala/vapi/libedata-book-%{gi_major}.deps
%{_datadir}/vala/vapi/libedata-book-%{gi_major}.vapi
%{_datadir}/vala/vapi/libedata-cal-2.0.deps
%{_datadir}/vala/vapi/libedata-cal-2.0.vapi
%{_datadir}/vala/vapi/libedataserver-1.2.deps
%{_datadir}/vala/vapi/libedataserver-1.2.vapi
%{_datadir}/vala/vapi/libedataserverui-1.2.deps
%{_datadir}/vala/vapi/libedataserverui-1.2.vapi
%{_datadir}/gir-1.0/EDataServerUI4-%{edata4_api}.gir
%{_datadir}/vala/vapi/libedataserverui4-1.0.{deps,vapi}
