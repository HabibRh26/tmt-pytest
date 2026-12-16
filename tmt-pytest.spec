Name:           tmt-pytest
Version:        0.0.0
Release:        %autorelease
Summary:        lorem ipsum

License:        GPL-3.0-or-later
URL:            https://github.com/HabibRh26/tmt-pytest
Source:         %{pypi_source tmt-pytest}

BuildArch:      noarch
BuildRequires:  python3-devel

%description
lorem ipsum


%prep
%autosetup -n fmf-jinja-%{version}


%generate_buildrequires
%pyproject_buildrequires #from current get me other dependencies (tmt, pytest, hatchling etc.)


%build
%pyproject_wheel # building e.g- pip install


%install
%pyproject_install
%pyproject_save_files tmt_pytest #exact match with parent folder name inside src


%check


%files -f %{pyproject_files}


%changelog
%autochangelog