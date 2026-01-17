#
# Conditional build:
%bcond_without	tests	# unit tests

Summary:	Pytest plugin for aiohttp support
Summary(pl.UTF-8):	Wtyczka pytesta do obsługi aiohttp
Name:		python3-pytest-aiohttp
Version:	1.1.0
Release:	1
License:	Apache v2.0
Group:		Libraries/Python
#Source0Download: https://pypi.org/simple/pytest-aiohttp/
Source0:	https://files.pythonhosted.org/packages/source/p/pytest-aiohttp/pytest_aiohttp-%{version}.tar.gz
# Source0-md5:	890d8b15de35e7febed2fae98525480a
Patch0:		pytest_aiohttp-tests.patch
URL:		https://pypi.org/project/pytest-aiohttp/
BuildRequires:	python3-modules >= 1:3.2
BuildRequires:	python3-setuptools >= 1:51.0
BuildRequires:	python3-setuptools_scm >= 6.2
BuildRequires:	python3-wheel >= 0.36
%if %{with tests}
BuildRequires:	python3-aiohttp >= 3.11
BuildRequires:	python3-pytest >= 6.1.0
BuildRequires:	python3-pytest-asyncio >= 0.17.2
%endif
BuildRequires:	rpm-pythonprov
BuildRequires:	rpmbuild(macros) >= 1.714
Requires:	python3-modules >= 1:3.2
BuildArch:	noarch
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
The library provides useful fixtures for creation test aiohttp server
and client.

%description -l pl.UTF-8
Biblioteka udostępnia wyposażenie przydatne do tworzenia testowych
serwerów i klientów aiohttp.

%package apidocs
Summary:	API documentation for Python pytest-aiohttp module
Summary(pl.UTF-8):	Dokumentacja API modułu Pythona pytest-aiohttp
Group:		Documentation

%description apidocs
API documentation for Python pytest-aiohttp module.

%description apidocs -l pl.UTF-8
Dokumentacja API modułu Pythona pytest-aiohttp.

%prep
%setup -q -n pytest_aiohttp-%{version}
%patch -P0 -p1

%build
%py3_build

%if %{with tests}
PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 \
PYTEST_PLUGINS=pytest_asyncio.plugin,pytest_aiohttp.plugin \
PYTHONPATH=$(pwd) \
%{__python3} -m pytest tests
%endif

%install
rm -rf $RPM_BUILD_ROOT

%py3_install

%clean
rm -rf $RPM_BUILD_ROOT

%files
%defattr(644,root,root,755)
%doc CHANGES.rst README.rst
%{py3_sitescriptdir}/pytest_aiohttp
%{py3_sitescriptdir}/pytest_aiohttp-%{version}-py*.egg-info
