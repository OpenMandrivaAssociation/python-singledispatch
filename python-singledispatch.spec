%define module	singledispatch

Name:		python-%{module}
Version:	3.4.0.3
Release:	3
Summary:	This library brings functools.singledispatch from Python 3.4 to Python 2.6-3.3
Group:		Development/Python
License:	MIT
URL:		https://docs.python.org/3/library/functools.html#functools.singledispatch
Source0:	https://pypi.python.org/packages/source/s/%{module}/%{module}-%{version}.tar.gz
BuildArch:	noarch
BuildRequires:	pkgconfig(python)
BuildRequires:	python-setuptools


%description
PEP 443 proposed to expose a mechanism in the functools standard library
module in Python 3.4 that provides a simple form of generic programming
known as single-dispatch generic functions.

This library is a backport of this functionality to Python 2.6 - 3.3.

%prep
%setup -q -n %{module}-%{version}

# Remove bundled egg-info
rm -rf %{module}.egg-info

# remove /usr/bin/env python from scripts
sed -i '1d' singledispatch.py
sed -i '1d' singledispatch_helpers.py

%build
python setup.py build

%install
python setup.py install --root=%{buildroot}
# brp-python-bytecompile only matches a one-digit Python minor, so it skips 3.15.
%py_compile %{buildroot}%{python_sitelib}

%files
%doc README.rst
%{python_sitelib}/%{module}.py*
%{python_sitelib}/%{module}_helpers.py*
%{python_sitelib}/%{module}-%{version}-py%{python_version}.egg-info
%{python_sitelib}/__pycache__/
