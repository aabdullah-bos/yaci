# 0.6.0

## Breaking

* Drop support for Python 2.7 and 3.7. yaci now requires Python 3.11 or later (`requires-python >=3.11`) and is tested on CPython 3.11, 3.12, 3.13, 3.14 and 3.15
* Remove the `six` runtime dependency. yaci has no runtime dependencies
* Remove the `test` and `all` extras. They never installed anything useful: use the `test` dependency group instead (`pip install . --group test`, pip 25.1 or later, or `uv pip install . --group test`)
* Remove module attributes that were only imports: `yaci.<module>.six` and the `__future__` features

## Other changes

* Run the test suite on current pytest (9.x): tests use `setup_method`/`teardown_method` and `unittest.mock` instead of the third-party `mock` package
* Replace Travis CI with GitHub Actions, testing on CPython 3.11 to 3.15
* Move packaging from `setup.py` to `pyproject.toml` (setuptools), with `yaci.__version__` as the single version source
* The wheel contains only the `yaci` package: `examples/` is no longer installed
* The sdist includes the full test suite and the CHANGELOG
* Declare the MIT license in the package metadata (`License-Expression: MIT`) and fill in the copyright line in `LICENSE.txt`
* Publish releases from GitHub Actions with PyPI trusted publishing

# 0.5.2

* Update dependencies to address security vulnerabilities

