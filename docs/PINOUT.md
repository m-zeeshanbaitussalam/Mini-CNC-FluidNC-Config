# ESP32-S3 FluidNC Pinout & Axis Calibration

| Axis | Steps / mm | Max Rate (mm/min) | Accel (mm/s²) | Max Travel (mm) | Step / Dir GPIO | Limit GPIO | Homing Cycle / Dir |
|---|---:|---:|---:|---:|---|---|---|
| **X** | `2556.3983` | `70.0` | `2.0` | `170.0` | `42` / `41:low` | `15:low:pu` (neg) | Cycle 2, `-` (`0 mm`) |
| **Y** | `1599.0410` | `70.0` | `2.0` | `200.0` | `40` / `39` | `16:low:pu` (pos) | Cycle 2, `+` (`200 mm`) |
| **Z** | `2632.1600` | `50.0` | `1.0` | `40.0` | `38` / `48:low` | `17:low:pu` (pos) | Cycle 1, `+` (`0 mm`) |

| Peripheral | GPIO |
|---|---|
| SPI MISO / MOSI / SCK | `13` / `11` / `12` |
| SD Card CS (`8 MHz`) | `10` |
| Z Touch Probe | `18:high:pd` |
