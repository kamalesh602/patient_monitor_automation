#include "patient_uart_output.h"
#include <stdio.h>

HAL_StatusTypeDef PatientUART_PrintReading(UART_HandleTypeDef *huart,
                                           const PatientReading *reading)
{
    char line[96];
    int length;

    if ((huart == NULL) || (reading == NULL)) {
        return HAL_ERROR;
    }

    length = snprintf(line, sizeof(line),
                      "HR:%u BPM | SpO2:%u%% | Temp:%u.%u C | Status:%s\r\n",
                      (unsigned int)reading->heart_rate_bpm,
                      (unsigned int)reading->spo2_percent,
                      (unsigned int)(reading->temperature_tenths_c / 10U),
                      (unsigned int)(reading->temperature_tenths_c % 10U),
                      PatientSimulation_StatusText(reading->status));

    if ((length < 0) || ((size_t)length >= sizeof(line))) {
        return HAL_ERROR;
    }

    return HAL_UART_Transmit(huart, (uint8_t *)line, (uint16_t)length, 1000U);
}
