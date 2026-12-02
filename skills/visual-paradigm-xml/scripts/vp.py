#!/usr/bin/env python3
"""Run one native Visual Paradigm CLI stage on a closed working copy.

Adapted from the Windows Community Edition 17.3 workflow. Review the
reopened XML and image before publishing. This helper never publishes.
"""

from __future__ import annotations

import argparse
import os
import subprocess
import sys
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import NoReturn

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def fail(message: str) -> NoReturn:
    print(f"Error: {message}", file=sys.stderr)
    sys.exit(1)


def _java_candidates() -> tuple[Path, ...]:
    exe = "java.exe" if os.name == "nt" else "java"
    return (
        Path("jre") / "bin" / exe,
        Path("jre") / "Contents" / "Home" / "bin" / exe,
    )


def _candidate_homes(base: Path) -> list[Path]:
    if base.suffix.lower() == ".app":
        # shortcut: macOS .app bundle layout is not verified on a real Mac.
        return [
            base / "Contents" / "Resources" / "app",
            base / "Contents" / "Resources",
            base / "Contents" / "Java",
            base / "Contents",
            base,
        ]
    return [base]


def _find_in_home(base: Path, tried: list[str]) -> tuple[Path, Path] | None:
    java_rel_paths = _java_candidates()
    for home in _candidate_homes(base):
        vp_bin = home / "bin"
        vp_lib = home / "lib"
        if not vp_bin.is_dir() or not vp_lib.is_dir():
            tried.append(f"{home} (missing bin/ or lib/)")
            continue
        for rel in java_rel_paths:
            java = home / rel
            if java.is_file():
                return vp_bin, java
            tried.append(str(java))
    return None


def resolve_vp_home(vp_home_arg: str | None) -> tuple[Path, Path]:
    tried: list[str] = []

    if vp_home_arg:
        base = Path(vp_home_arg).expanduser().resolve()
        found = _find_in_home(base, tried)
        if found:
            return found
    elif sys.platform == "win32":
        program_files = os.environ.get("ProgramFiles")
        if program_files:
            pf = Path(program_files)
            matches = sorted(
                (p for p in pf.glob("Visual Paradigm*") if p.is_dir()),
                key=lambda p: p.name,
                reverse=True,
            )
            if matches:
                found = _find_in_home(matches[0], tried)
                if found:
                    return found
            else:
                tried.append(str(pf / "Visual Paradigm*"))
        else:
            tried.append("%ProgramFiles% (unset)")
    elif sys.platform == "darwin":
        apps = Path("/Applications")
        matches = sorted(
            (p for p in apps.glob("Visual Paradigm*.app") if p.is_dir()),
            key=lambda p: p.name,
            reverse=True,
        )
        if matches:
            found = _find_in_home(matches[0], tried)
            if found:
                return found
        else:
            tried.append("/Applications/Visual Paradigm*.app")
    else:
        tried.append(f"no default install path for platform '{sys.platform}'")

    tried_text = ", ".join(tried) if tried else "none"
    fail(
        "Could not find a Visual Paradigm installation with bin, lib, and bundled Java. "
        f"Pass --vp-home <dir>. Tried: {tried_text}"
    )


def validate_project_xml(xml_path: Path, error_message: str) -> None:
    try:
        tree = ET.parse(xml_path)
    except (ET.ParseError, OSError) as exc:
        fail(f"{error_message}: {exc}")
    root = tree.getroot()
    local_name = root.tag.rsplit("}", 1)[-1]
    if local_name != "Project":
        fail(error_message)


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Run one native Visual Paradigm CLI stage on a closed working copy."
    )
    parser.add_argument(
        "action",
        choices=("export-xml", "import-xml", "export-png"),
        help="Visual Paradigm CLI stage to run.",
    )
    parser.add_argument(
        "--project",
        required=True,
        help="Path to a closed working copy .vpp file.",
    )
    parser.add_argument(
        "--path",
        required=True,
        help="Output folder (export-xml), input XML file (import-xml), or output .png file (export-png).",
    )
    parser.add_argument(
        "--diagram",
        help="Exact internal diagram name (required for export-png; '*' is not allowed).",
    )
    parser.add_argument(
        "--vp-home",
        dest="vp_home",
        help="Visual Paradigm installation directory (auto-detected on Windows and macOS if omitted).",
    )
    parser.add_argument(
        "--upgrade-project",
        action="store_true",
        help="Pass -upgrade-project for an older .vpp format (use on a copy only).",
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> None:
    args = parse_args(argv)

    project_input = Path(args.project)
    if not project_input.is_file() or project_input.suffix.lower() != ".vpp":
        fail("Project must be a working .vpp file.")
    project = project_input.resolve()

    locks = (
        project.parent / f".{project.name}.lck",
        Path(f"{project}.lck"),
    )
    for lock in locks:
        if lock.exists():
            fail(f"Project lock exists: {lock}. Resolve the editor session before retrying.")

    vp_bin, java_exe = resolve_vp_home(args.vp_home)

    target = Path(args.path).resolve()
    cli_args: list[str] = ["-project", str(project)]
    artifact: Path | None = None

    if args.action == "export-xml":
        if not target.exists():
            target.mkdir(parents=True, exist_ok=True)
        if not target.is_dir() or any(target.iterdir()):
            fail("export-xml requires a fresh, empty output directory.")
        command = "ExportXML"
        cli_args.extend(["-out", str(target), "-simple", "-noimage"])
        artifact = target / "project.xml"
    elif args.action == "import-xml":
        if not target.is_file():
            fail("import-xml requires a prepared XML file.")
        validate_project_xml(target, "Expected a Visual Paradigm project XML document.")
        command = "ImportXML"
        cli_args.extend(["-file", str(target), "-skipProjectProperties"])
    else:
        if not args.diagram or args.diagram == "*" or target.suffix.lower() != ".png":
            fail("export-png requires one internal diagram name and a .png output path.")
        if target.exists() or not target.parent.is_dir():
            fail("export-png requires a new file in an existing output directory.")
        command = "ExportDiagramImage"
        cli_args.extend(
            ["-out", str(target), "-diagram", args.diagram, "-type", "png_with_background"]
        )
        artifact = target

    if args.upgrade_project:
        cli_args.append("-upgrade-project")

    classpath = os.pathsep.join([".", "../lib/*", "../ormlib/*"])
    cmd = [
        str(java_exe),
        "-Xmx1024m",
        "-Djava.awt.headless=true",
        "-cp",
        classpath,
        f"com.vp.cmd.{command}",
        *cli_args,
    ]

    # Java prints harmless 'illegal reflective access' warnings on stderr;
    # the exit code below is the real check.
    try:
        result = subprocess.run(cmd, cwd=str(vp_bin), check=False)
    except OSError as exc:
        fail(f"Failed to launch Java ({java_exe}): {exc}")

    if result.returncode != 0:
        fail(f"{command} failed with exit code {result.returncode}.")

    if artifact is not None:
        if not artifact.is_file() or artifact.stat().st_size == 0:
            fail(f"{command} did not produce the expected output: {artifact}")
        if args.action == "export-xml":
            validate_project_xml(
                artifact,
                "ExportXML did not produce a Visual Paradigm project XML document.",
            )
        else:
            with artifact.open("rb") as fh:
                signature = fh.read(8)
            if signature != PNG_SIGNATURE:
                fail("ExportDiagramImage did not produce a PNG.")
        print(artifact)


if __name__ == "__main__":
    main()
