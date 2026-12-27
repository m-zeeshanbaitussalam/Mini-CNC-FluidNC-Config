# Mini-CNC-FluidNC-Config

<p align="center"><img src="assets/social_preview.png" alt="Mini-CNC-FluidNC-Config banner" width="100%" /></p>

[![CI](https://github.com/m-zeeshanbaitussalam/Mini-CNC-FluidNC-Config/actions/workflows/ci.yml/badge.svg)](https://github.com/m-zeeshanbaitussalam/Mini-CNC-FluidNC-Config/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

Verified **FluidNC ESP32-S3 RMT-stepping configuration** for a 3-axis Cartesian desktop CNC retrofit (`Heavy CNC S3 Upgrade`), including calibrated `steps_per_mm`, homing cycles, hard limits, SD card SPI, and touch probe pinout.

## Files
- [config/config.yaml](config/config.yaml) — Upload directly via FluidNC WebUI
- [docs/PINOUT.md](docs/PINOUT.md) — Complete axis calibration & GPIO map
- [tests/test_fluidnc_config.py](tests/test_fluidnc_config.py) — CI YAML schema & GPIO-collision check

## Safety Reminder
Double-check limit-switch polarity (`:low:pu`), probe logic (`:high:pd`), and homing direction before powering stepper drivers at full torque.

## Author & License
Authored by **Muhammad Zeeshan** · [MIT License](LICENSE)
