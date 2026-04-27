Name:           perl-IO-All
Version:        0.87
Release:        1%{?dist}
Summary:        IO::All Perl module
Summary(ru):    Универсальный IO-объект для Perl
License:        GPL-1.0-or-later OR Artistic-1.0-Perl
URL:            https://metacpan.org/release/IO-All
Source0:        https://cpan.metacpan.org/authors/id/F/FR/FREW/IO-All-%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildArch:      noarch

BuildRequires:  make
BuildRequires:  perl
BuildRequires:  perl(ExtUtils::MakeMaker)

# RU: Минимальные runtime-зависимости (остальное подтянет генератор perl() по использованию).
# EN: Minimal runtime dependencies (the rest will be pulled by perl() generator as needed).
Requires:       perl(File::Copy)
Requires:       perl(File::MimeInfo)
Requires:       perl(File::Path)
Requires:       perl(File::ReadBackwards)
Requires:       perl(IO::Handle)
Requires:       perl(Tie::File)
Requires:       perl(warnings)

%{?perl_default_filter}

%description
The IO::All object is a proxy for IO::File, IO::Dir, IO::Socket, IO::String, Tie::File, File::Spec, File::Path and File::ReadBackwards; as well as DBM/MLDBM-related modules. It provides a unified, convenient API and adds many helpful file and stream manipulation methods.

%description -l ru
IO::All — универсальный прокси-объект для IO::File, IO::Dir, IO::Socket, IO::String, Tie::File, File::Spec, File::Path и File::ReadBackwards, а также DBM/MLDBM-модулей. Он предоставляет единый удобный интерфейс и множество дополнительных методов для работы с файлами и потоками.

%prep
%autosetup -n IO-All-%{version}

# RU: Perl-модули не должны быть исполняемыми.
# EN: Perl module files must not be executable.
find -type f -perm /0100 -name '*.pm' -exec chmod -c a-x {} \;

%build
PERL_MM_USE_DEFAULT=1 \
%{__perl} Makefile.PL \
    INSTALLDIRS=vendor \
    NO_PACKLIST=1 \
    NO_PERLLOCAL=1
%make_build

%install
%{__make} pure_install DESTDIR=%{buildroot}

find %{buildroot} -type f -name perllocal.pod -delete
%perl_process_packlist
find %{buildroot} -type f -name '*.bs' -size 0 -delete
%perl_gen_filelist

%{_fixperms} -c %{buildroot}

%files -f %{name}.files
%license LICENSE
%doc Changes CONTRIBUTING README example/

%changelog
* Tue Jan 20 2026 NiceOS Team <niceos@ncsgp.ru> - 0.87-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
