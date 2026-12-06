---
name: render-world
description: Render a Minecraft Java Edition world with this repository's Overviewer, accepting either a world name from the platform's default Minecraft saves directory or an explicit world path. Use when asked to render, update, or generate a map for a Minecraft world.
---

# Render a Minecraft world

Use `.github\skills\render-world\render_world.py` to render one Java Edition
world with this checkout of Overviewer.

The optional invocation arguments are available in `$ARGUMENTS`. Accept a world
name or path and, optionally, an output directory.

## Gather the inputs

1. If `$ARGUMENTS` identifies both the world and output, use them.
2. If it identifies only the world, default the output to
   `<repository>\temp\<world-folder-name>`.
3. If it does not identify a world, ask the user once for:
   - the world name from Minecraft's standard saves directory, or the full path
     to the world folder containing `level.dat`;
   - an optional output directory. Explain that omitting it uses
     `<repository>\temp\<world-folder-name>`.
4. Preserve paths containing spaces. Do not guess or enumerate a different
   world when the supplied world cannot be resolved; ask the user to correct or
   locate it.

## Render

From the repository root, run the launcher with the resolved inputs:

```text
python .github\skills\render-world\render_world.py "<world-or-path>"
```

For a custom output directory, append:

```text
--output "<output-path>"
```

Optional user-requested settings may be forwarded through `--rendermodes`
and `--processes`. Do not add `--forcerender` unless the user explicitly asks
for a complete rebuild.

The launcher:

- resolves a bare world name under the standard saves directory for Windows,
  macOS, or Linux;
- accepts an absolute or repository-relative world path;
- validates that the selected directory contains `level.dat`;
- defaults output to this repository's `temp` directory;
- runs this checkout's `overviewer.py` with the current Python interpreter.

Run the command from the repository root and keep the render attached long
enough to capture failures. A first render can take a long time, so report the
running output location rather than treating a long duration as a failure.

If the launcher reports a missing Python dependency or an unbuilt
`c_overviewer` extension, tell the user what failed. Before installing packages
or building the extension, obtain any required permission and follow the
repository's build instructions in `docs\building.rst`.

## Verify and report

After the launcher exits successfully, verify that
`<output>\index.html` exists. Report the world path, output directory, and
whether the render completed or remains running. Do not claim completion from
the launcher starting alone.
