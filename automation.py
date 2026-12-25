#!/usr/bin/env python3
"""Configurable Windows automation scaffold for STM32CubeIDE + PICSimLab.

This tool does not flash physical hardware and is not a medical device.
"""
from __future__ import annotations

import argparse
import json
import logging
import shlex
import subprocess
import sys
from datetime import datetime
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent
CONFIG_PATH = ROOT / "config.json"
LOG_DIR = ROOT / "logs"


def load_config() -> dict[str, Any]:
    if not CONFIG_PATH.is_file():
        raise FileNotFoundError(
            f"Missing {CONFIG_PATH}. Copy config.example.json to config.json "
            "and edit the paths and commands first."
        )
    with CONFIG_PATH.open("r", encoding="utf-8") as f:
        config = json.load(f)
    if not isinstance(config, dict):
        raise ValueError("config.json must contain a JSON object.")
    return config


def setup_logging() -> None:
    LOG_DIR.mkdir(exist_ok=True)
    logfile = LOG_DIR / f"run-{datetime.now():%Y%m%d-%H%M%S}.log"
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s %(levelname)s: %(message)s",
        handlers=[
            logging.FileHandler(logfile, encoding="utf-8"),
            logging.StreamHandler(sys.stdout),
        ],
    )
    logging.info("Log file: %s", logfile)


def resolve_path(value: str, key: str) -> Path:
    if not value or "PATH/TO" in value:
        raise ValueError(f"Set a real path for '{key}' in config.json.")
    return Path(value).expanduser()


def run_command(command: list[str], cwd: Path, label: str) -> None:
    if not command:
        raise ValueError(
            f"No command configured for {label}. Add its exact argument list "
            "to config.json after checking your installed tool's syntax."
        )
    logging.info("Running %s: %s", label, subprocess.list2cmdline(command))
    result = subprocess.run(command, cwd=str(cwd), check=False)
    if result.returncode != 0:
        raise RuntimeError(f"{label} failed with exit code {result.returncode}.")


def check_config(config: dict[str, Any]) -> tuple[Path, Path]:
    project_dir = resolve_path(str(config.get("project_dir", "")), "project_dir")
    firmware = resolve_path(str(config.get("firmware_path", "")), "firmware_path")
    if not project_dir.is_dir():
        raise FileNotFoundError(f"Project folder not found: {project_dir}")
    if not (project_dir / ".project").is_file():
        logging.warning("No .project file found in project_dir; confirm this is the CubeIDE project root.")
    tool = config.get("picsimlab_tool_exe", "")
    if tool and "PATH/TO" not in str(tool) and not Path(tool).is_file():
        logging.warning("PICSimLab tool path does not exist yet: %s", tool)
    logging.info("Project folder: %s", project_dir)
    logging.info("Expected firmware: %s", firmware)
    return project_dir, firmware


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="validate configuration and paths only")
    args = parser.parse_args()

    try:
        setup_logging()
        config = load_config()
        project_dir, firmware = check_config(config)
        if args.check:
            logging.info("Configuration check completed. No build or simulator was started.")
            return 0

        build_command = config.get("build_command", [])
        if build_command:
            if not isinstance(build_command, list) or not all(isinstance(x, str) for x in build_command):
                raise ValueError("build_command must be a JSON array of strings.")
            run_command(build_command, project_dir, "STM32 build")
        else:
            logging.warning("No build command configured; skipping build.")

        if not firmware.is_file():
            raise FileNotFoundError(f"Firmware file not found: {firmware}")

        size = firmware.stat().st_size
        minimum = int(config.get("minimum_firmware_bytes", 128))
        logging.info("Firmware size: %d bytes", size)
        if size < minimum:
            raise ValueError(
                f"Firmware is only {size} bytes; configured minimum is {minimum}. "
                "Inspect the build output before loading it into the simulator."
            )

        if config.get("launch_picsimlab", False):
            simulator = resolve_path(str(config.get("picsimlab_exe", "")), "picsimlab_exe")
            if not simulator.is_file():
                raise FileNotFoundError(f"PICSimLab executable not found: {simulator}")
            logging.info("Launching PICSimLab: %s", simulator)
            subprocess.Popen([str(simulator)], cwd=str(simulator.parent))

        load_command = config.get("picsimlab_load_command", [])
        if load_command:
            if not isinstance(load_command, list) or not all(isinstance(x, str) for x in load_command):
                raise ValueError("picsimlab_load_command must be a JSON array of strings.")
            command = [part.replace("{firmware}", str(firmware)) for part in load_command]
            run_command(command, project_dir, "PICSimLab firmware load")
        else:
            logging.info("No PICSimLab load command configured; firmware was validated but not loaded.")

        logging.info("Automation run completed.")
        return 0
    except Exception as exc:
        logging.exception("Automation stopped: %s", exc)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
