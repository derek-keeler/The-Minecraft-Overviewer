# Repository Agent Instructions

This is the canonical instruction file for coding agents in this repository.
Tool-specific files should point here instead of duplicating these instructions.

## Project overview

The Minecraft Overviewer renders Minecraft Java Edition worlds into static
interactive maps. Most application code is Python, with performance-sensitive
rendering implemented by the C extension in `overviewer_core/src`.

- `overviewer.py`: command-line entry point.
- `overviewer_core/`: world parsing, rendering, textures, configuration, and
  web assets.
- `overviewer_core/src/`: native C extension sources and headers.
- `test/`: unit and compatibility tests.
- `docs/`: Sphinx documentation.
- `.github/skills/`: repository-local Copilot skills and reusable workflows.

## Development environment

- Python 3.10 or newer is required.
- Install Python dependencies with `python -m pip install -r requirements.txt`.
- Build the native extension with `python setup.py build`.
- The C extension requires Pillow headers that exactly match the installed
  Pillow version. Follow `docs/building.rst` for the platform-specific setup;
  do not substitute headers from another Pillow release.
- Do not commit virtual environments, build outputs, Pillow headers, or
  machine-specific Minecraft paths.

## Common checks

Run the smallest relevant test set after a change. The full unit suite is:

```text
python -m pytest
```

For a focused test, run `python -m pytest test/<test_file>.py`. Source runs
require the in-place native extension to have been built first.

When changing render or world-format behavior, also consider a targeted
compatibility fixture under `test/compat/` and update `docs/running.rst` when
user-visible behavior changes.

## Rendering and generated files

Basic rendering uses:

```text
python overviewer.py "<world-name-or-path>" "<output-directory>"
```

The `render-world` skill is the preferred Copilot workflow for interactive
local renders. It defaults output to `temp/<world-folder-name>`.

Do not edit generated outputs such as `overviewer_core/overviewer_version.py`,
`overviewer_core/src/primitives.h`, build products, cached data, or files in
`temp/`. The relevant source or generator must be changed instead.

## Working conventions

- Preserve Python 3.10 compatibility and existing cross-platform behavior.
- Keep public command-line and configuration behavior backward compatible
  unless a task explicitly changes it.
- Follow the surrounding Python and C style; make surgical changes rather than
  unrelated refactors.
- Add focused regression tests for behavior changes and edge cases.
- Update directly related documentation when commands, supported world formats,
  render behavior, or configuration changes.
- Do not overwrite unrelated work already present in the worktree.
- Never commit credentials, personal world data, machine-specific paths, or
  rendered world contents.
