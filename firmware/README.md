# STM32 Patient Monitor — simulated firmware module

Target project: STM32F103C8Tx / STM32CubeIDE.

## What this module does

- Cycles through a fixed sequence of demonstration heart-rate, SpO2, and temperature values.
- Labels each row with a preassigned demonstration status.
- Reads no sensors and makes no real patient measurements.
- Uses standard C types only; it does not depend on a particular STM32 HAL setup.

## Add it to STM32CubeIDE

1. Copy `patient_simulation.c` into your project's `Core/Src/` folder.
2. Copy `patient_simulation.h` into your project's `Core/Inc/` folder.
3. In `main.c`, include `patient_simulation.h`.
4. After the generated peripheral initialization calls, call `PatientSimulation_Init();`.
5. In the main loop, call `PatientSimulation_Next()` and inspect the returned fields.
6. Configure UART separately in CubeMX/CubeIDE before sending text to a serial terminal. UART output code is intentionally not assumed here because the uploaded project configuration has not been verified.

Example main-loop use:

```c
PatientReading reading = PatientSimulation_Next();
/* reading.heart_rate_bpm */
/* reading.spo2_percent */
/* reading.temperature_tenths_c  (e.g. 365 means 36.5 C) */
/* PatientSimulation_StatusText(reading.status) */
HAL_Delay(1000);
```

## Important

The values and labels are illustrative software test data. The thresholds/status labels are not clinical guidance. This is not a medical device and must not be used for diagnosis, treatment, or monitoring a real person. Physical sensors, calibration, validation, and appropriate safety review are required before any hardware demonstration.
