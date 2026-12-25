# Emertxe Patient Monitor – Automation Starter

A Windows-first automation scaffold for an STM32-based patient-monitoring project using STM32CubeIDE and PICSimLab.

## Current scope

- Keep project-specific paths and commands in a local configuration file.
- Run an optional STM32CubeIDE build command.
- Validate that the generated firmware file exists and is not an obviously tiny placeholder.
- Optionally launch PICSimLab and pass a configured firmware-load command.
- Save a timestamped log for each run.

> **Hardware and firmware are not yet verified.** This starter does not claim that a patient sensor, STM32 target, or PICSimLab board is configured. Do not connect it to a real patient or use it for medical decisions. This is a development/demo project only.

## Requirements

- Windows 10/11
- Python 3.10+
- STM32CubeIDE installed
- PICSimLab installed
- The actual STM32CubeIDE project and a compatible PICSimLab board/model

## Setup

1. Clone this repository.
2. Copy `config.example.json` to `config.json`.
3. Edit paths and commands in `config.json` for your installed versions and actual project.
4. Run:

```powershell
py -3 automation.py --check
```

5. After configuring and reviewing the commands, run:

```powershell
py -3 automation.py
```

The script will not invent a build command or simulator command. Configure those explicitly first.

## Configuration notes

- `build_command`: optional list of command arguments. Use the exact build command supported by your STM32CubeIDE installation/project.
- `firmware_path`: path to the generated `.bin` file.
- `picsimlab_exe`: path to `picsimlab.exe`.
- `picsimlab_load_command`: optional list of arguments for the installed PICSimLab command-line tool. Replace `{firmware}` with the firmware path. Confirm the syntax for your installed PICSimLab version before enabling it.

## Safety and validation

The earlier reported BIN size was 64 bytes. That is a reason to inspect the build output, not proof by itself that the firmware is invalid. This starter blocks firmware smaller than the configurable minimum (default 128 bytes) until you deliberately change the setting after checking the build. It does not flash hardware.

## Next information needed

Upload the complete STM32CubeIDE project (including `.project`, `.cproject`, `Core/`, and `Drivers/`) so the build command and firmware target can be configured accurately.
