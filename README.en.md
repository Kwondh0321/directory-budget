# directory-budget

[한국어](README.md)

Check directory byte and file-count budgets.

A small, dependency-free Python command-line tool that does one job well:
**check directory budgets**.

## Highlights

- Focused CLI with predictable text output
- Python standard library only at runtime
- Importable core functions for reuse in scripts
- Unit tests and GitHub Actions CI

## Requirements

Python 3.11 or newer.

## Install

~~~bash
git clone https://github.com/Kwondh0321/directory-budget.git
cd directory-budget
python -m pip install .
~~~

For an isolated command-line installation, pipx install . also works.

## Quick start

~~~bash
directory-budget . --max-files 1000 --max-bytes 10M
~~~

Run directory-budget --help for every option.

## Development

~~~bash
python -m unittest discover -s tests -v
python directory_budget.py --help
~~~

## Scope

This repository intentionally stays small. It favors transparent behavior,
standard formats, and composability with shell pipelines over a large
dependency tree or an interactive interface.

## License

MIT
