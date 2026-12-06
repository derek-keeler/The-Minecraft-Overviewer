#!/usr/bin/env python3

import argparse
import os
from pathlib import Path
import platform
import subprocess
import sys


REPOSITORY = Path(__file__).resolve().parents[3]


def default_saves_directory():
    home = Path.home()
    system = platform.system()
    if system == "Windows":
        appdata = os.environ.get("APPDATA")
        minecraft_home = (
            Path(appdata)
            if appdata
            else home / "AppData" / "Roaming"
        )
        return minecraft_home / ".minecraft" / "saves"
    if system == "Darwin":
        return home / "Library" / "Application Support" / "minecraft" / "saves"
    return home / ".minecraft" / "saves"


def resolve_path(value):
    path = Path(value).expanduser()
    if not path.is_absolute():
        path = REPOSITORY / path
    return path.resolve()


def resolve_world(value):
    candidate = resolve_path(value)
    if candidate.is_dir():
        return candidate

    if Path(value).name != value or candidate != (REPOSITORY / value).resolve():
        return None

    candidate = default_saves_directory() / value
    return candidate.resolve() if candidate.is_dir() else None


def parse_args():
    parser = argparse.ArgumentParser(
        description="Render a Minecraft Java Edition world with Overviewer."
    )
    parser.add_argument(
        "world",
        help=(
            "World name in the default Minecraft saves directory, "
            "or a path to a world folder."
        ),
    )
    parser.add_argument(
        "--output",
        help="Output directory. Defaults to the repository's temp/<world-folder-name>.",
    )
    parser.add_argument(
        "--rendermodes",
        help="Comma-separated Overviewer render modes to pass through.",
    )
    parser.add_argument(
        "--processes",
        type=int,
        help="Number of local worker processes to use.",
    )
    return parser.parse_args()


def main():
    args = parse_args()
    world = resolve_world(args.world)
    if world is None or not (world / "level.dat").is_file():
        candidate = resolve_path(args.world)
        invalid_world = world or (candidate if candidate.exists() else None)
        if invalid_world is not None:
            print(
                f"World folder is missing level.dat: {invalid_world}",
                file=sys.stderr,
            )
        else:
            print(
                f"World not found: {args.world!r}. "
                f"Tried repository-relative paths and {default_saves_directory()}.",
                file=sys.stderr,
            )
        return 2

    output = (
        resolve_path(args.output)
        if args.output
        else REPOSITORY / "temp" / world.name
    )
    output.mkdir(parents=True, exist_ok=True)

    command = [sys.executable, str(REPOSITORY / "overviewer.py")]
    if args.rendermodes:
        command.append(f"--rendermodes={args.rendermodes}")
    if args.processes is not None:
        command.extend(["--processes", str(args.processes)])
    command.extend([str(world), str(output)])

    print(f"World:  {world}", flush=True)
    print(f"Output: {output}", flush=True)
    print(f"Command: {' '.join(command)}", flush=True)
    return subprocess.run(command, cwd=REPOSITORY, check=False).returncode


if __name__ == "__main__":
    raise SystemExit(main())
