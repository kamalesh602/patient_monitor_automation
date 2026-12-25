#ifndef PATIENT_UART_OUTPUT_H
#define PATIENT_UART_OUTPUT_H

#include "stm32f1xx_hal.h"
#include "patient_simulation.h"

/*
 * Sends one simulated reading through the UART handle selected/configured
 * by the STM32CubeIDE project (for example, huart1).
 * Returns HAL_OK when the complete line is transmitted.
 */
HAL_StatusTypeDef PatientUART_PrintReading(UART_HandleTypeDef *huart,
                                           const PatientReading *reading);

#endif
