# Releasing PyTekt

Editing GitHub source does not update the package installed from PyPI. Users
receive a release only after its distribution files have been uploaded to PyPI.

## Prepare the version

1. Check the existing [PyPI release history](https://pypi.org/project/pytekt/#history).
   If 0.2.1 is already published, use a new version such as 0.2.2; PyPI does not
   allow replacing an uploaded distribution with different contents.
2. Keep `pyproject.toml`, `setup.py`, and `pytekt.__version__` in agreement.
   Update the README and changelog for the features actually included.
3. Review the release diff. This workspace also contains work intended for
   0.2.2; decide which changes belong in the release before committing or tagging.
4. Keep optional runtime dependencies synchronized between `pyproject.toml` and
   `setup.py`. `[full]` should include every optional runtime stack, including
   Plotly from `[viz3d]`; development tools have a separate `[dev]` extra.

## Build and verify

Use a clean checkout of the intended release commit and a fresh environment.
Native extensions currently require a C++ compiler when building from source.
Build isolation installs the Python build dependencies automatically.

```bash
python -m pip install --upgrade pip
python -m pip install build twine
python -m pip install -e ".[dev]"
python -m pytest
# Use an empty output directory for each release:
python -m build --outdir release-dist/0.2.1
python -m twine check --strict release-dist/0.2.1/*
```

`python -m build` builds a wheel from the source distribution. This catches
missing native headers and other files that an editable installation can hide.
The packaging CI job also installs the resulting wheel outside the checkout and
checks its version, imports, CLI, and dependency compatibility.

The locally built native wheel targets the build machine's platform and Python
ABI. For broad binary coverage, add a wheel matrix (for example, cibuildwheel)
for the supported operating systems and Python versions, and test those wheels.
Keep the source distribution for platforms that build locally.

## Publish

Only upload reviewed artifacts after the tests, packaging job, and metadata
checks pass. An optional TestPyPI rehearsal uses:

```bash
python -m twine upload --repository testpypi release-dist/0.2.1/*
```

For the production release, authenticate with a project-scoped PyPI token and:

```bash
python -m twine upload release-dist/0.2.1/*
```

For future automation, configure a
[PyPI Trusted Publisher](https://docs.pypi.org/trusted-publishers/) for the
repository and release workflow. No publishing workflow is enabled here.
After uploading, tag the exact release commit and create matching release notes.

From a fresh environment outside the repository, confirm the published version:

```bash
python -m pip install --upgrade "pytekt==0.2.1"
python -m pytekt --version
python -m pip check
python -m pytekt doctor
```

## Commands for users

```bash
# New installation:
python -m pip install pytekt
# Update an existing installation:
python -m pip install --upgrade pytekt
# Update with every optional runtime stack:
python -m pip install --upgrade "pytekt[full]"
# Reproduce this specific release with every stack:
python -m pip install --upgrade "pytekt[full]==0.2.1"
```

Plain `pip install pytekt` can keep an existing version. Extras install optional
dependencies; they do not automatically upgrade PyTekt without `--upgrade`.
Restart active notebook kernels and services after upgrading.
