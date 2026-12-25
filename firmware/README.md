# STM32 Patient Monitor — simulated firmware module

Target project: STM32F103C8Tx / STM32CubeIDE.

## What this module does

- Cycles through a fixed sequence of demonstration heart-rate, SpO2, and temperature values.
- Labels each row with a preassigned demonstration status.
- Reads no sensors and makes no real patient measurements.
- Uses the STM32 HAL only for the UART output helper.

## Add the simulation and UART files to STM32CubeIDE

Copy these files into the matching folders in your STM32CubeIDE project:

| Repository file | STM32CubeIDE destination |
|---|---|
| `patient_simulation.h` | `Core/Inc/` |
| `patient_uart_output.h` | `Core/Inc/` |
| `patient_simulation.c` | `Core/Src/` |
| `patient_uart_output.c` | `Core/Src/` |

## USART1 configuration

In the project's `.ioc` file, configure:

- Connectivity → USART1 → Mode: Asynchronous
- Baud rate: 115200 Bits/s
- Word length: 8 Bits
- Parity: None
- Stop bits: 1
- Hardware flow control: None
- USART1 pins on STM32F103C8Tx (default mapping): PA9 = TX, PA10 = RX

Save the `.ioc` file and let STM32CubeIDE regenerate code. The generated project should contain a UART handle named `huart1` and an initialization function named `MX_USART1_UART_Init()`. If CubeIDE chooses a different handle name, use that actual name in the call below.

## Integrate in Core/Src/main.c

Add these includes with the other includes:

```c
#include "patient_simulation.h"
#include "patient_uart_output.h"
```

Keep the generated `MX_USART1_UART_Init();` call in the peripheral initialization section. After all peripheral initialization calls, initialize the demo sequence:

```c
PatientSimulation_Init();
```

Inside the existing `while (1)` loop, add:

```c
PatientReading reading = PatientSimulation_Next();
(void)PatientUART_PrintReading(&huart1, &reading);
HAL_Delay(1000);
```

Do not add a second `main()` function. Put the declaration of `PatientReading reading` inside the loop as shown, or declare it once before the loop and assign it inside the loop.

## USB-to-UART wiring and terminal

For a USB-to-TTL adapter with 3.3 V logic:

- STM32 PA9 (USART1 TX) → adapter RX
- STM32 GND → adapter GND
- Adapter TX → STM32 PA10 (USART1 RX), only if receive is needed
- Do not connect a 5 V UART signal to the STM32 pins.

Open a serial terminal on the adapter's COM port using 115200 baud, 8 data bits, no parity, 1 stop bit (8-N-1), and no flow control. The TX line alone is enough to view the output.

Expected output format:

```text
HR:72 BPM | SpO2:98% | Temp:36.5 C | Status:NORMAL
HR:78 BPM | SpO2:97% | Temp:36.8 C | Status:NORMAL
HR:96 BPM | SpO2:95% | Temp:37.2 C | Status:WARNING
```

## Important verification notes

This repository does not contain your original STM32CubeIDE `.ioc` file or generated `Core/Src/main.c`, so those local project settings cannot be changed remotely from this repository. The instructions above are the exact USART1 settings and integration code to apply in that project. A successful GitHub commit does not mean the firmware has compiled or the physical UART has been tested. Confirm by building in STM32CubeIDE and seeing the lines in a serial terminal.

The values and labels are illustrative software test data. No physical sensor is read; thresholds/status labels are not clinical guidance. This is not a medical device and must not be used for diagnosis, treatment, or monitoring a real person. Physical sensors, calibration, validation, and appropriate safety review are required before any hardware demonstration.
