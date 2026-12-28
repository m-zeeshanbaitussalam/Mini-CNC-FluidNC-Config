# Mini-CNC-FluidNC-Config

<p align="center"><img src="assets/social_preview.png" alt="Mini-CNC-FluidNC-Config banner" width="100%" /></p>

[![CI](https://github.com/m-zeeshanbaitussalam/Mini-CNC-FluidNC-Config/actions/workflows/ci.yml/badge.svg)](https://github.com/m-zeeshanbaitussalam/Mini-CNC-FluidNC-Config/actions/workflows/ci.yml)
[![Target: ESP32-S3](https://img.shields.io/badge/MCU-ESP32--S3%20RMT-4ade80)](config/config.yaml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

Verified **FluidNC ESP32-S3 RMT-stepping configuration** (`pulse_us: 4`, `dir_delay_us: 2`, `idle_ms: 250`) for a 3-axis Cartesian desktop CNC retrofit (`Heavy CNC S3 Upgrade`), including calibrated `steps_per_mm`, homing cycles, hard limits, SD card SPI, and Z touch probe pinout.

## Axis Calibration & Pin Map (`config/config.yaml`)
| Axis | Steps / mm | Max Rate (`mm/min`) | Accel (`mm/s²`) | Max Travel (`mm`) | Step / Dir GPIO | Limit GPIO | Homing |
|---|---:|---:|---:|---:|---|---|---|
| **X** | `2556.3983` | `70.0` | `2.0` | `170.0` | `42` / `41:low` | `15:low:pu` (neg) | Cycle 2, `-` (`0 mm`) |
| **Y** | `1599.0410` | `70.0` | `2.0` | `200.0` | `40` / `39` | `16:low:pu` (pos) | Cycle 2, `+` (`200 mm`) |
| **Z** | `2632.1600` | `50.0` | `1.0` | `40.0` | `38` / `48:low` | `17:low:pu` (pos) | Cycle 1, `+` (`0 mm`) |

| Peripheral | GPIO |
|---|---|
| SPI `MISO` / `MOSI` / `SCK` | `13` / `11` / `12` |
| SD Card `CS` (`8 MHz`) | `10` |
| Z Touch Probe | `18:high:pd` |

*(Full reference table also in [docs/PINOUT.md](docs/PINOUT.md).)*

## Quick Start (Flashing to FluidNC)
1. Upload [config/config.yaml](config/config.yaml) to your ESP32-S3 via the **FluidNC WebUI** (`FluidNC → Upload`).
2. Reboot the controller and run `$Startup/Check` or inspect boot logs over serial (`115200 baud`) for zero config errors.
3. Verify each limit switch (`?` status report) and probe trigger logic **before** running `$H` homing.

## Safety Checklist
- Keep one hand on the **E-stop / power switch** during the first homing move.
- Double-check limit-switch polarity (`:low:pu`), probe polarity (`:high:pd`), and axis direction flags (`:low`).
- Back up your board's original `config.yaml` before overwriting.

## Running Automated Config Tests
```bash
python -m unittest discover -s tests -v
```
*(CI validates YAML schema completeness and checks for duplicate GPIO assignments.)*

## Author & License
Authored by **Muhammad Zeeshan** ([GitHub](https://github.com/m-zeeshanbaitussalam)) · [MIT License](LICENSE)
