#ifndef PATIENT_SIMULATION_H
#define PATIENT_SIMULATION_H

#include <stdint.h>

typedef enum {
    PATIENT_STATUS_NORMAL = 0,
    PATIENT_STATUS_WARNING,
    PATIENT_STATUS_CRITICAL
} PatientStatus;

typedef struct {
    uint16_t heart_rate_bpm;
    uint8_t spo2_percent;
    uint16_t temperature_tenths_c;
    PatientStatus status;
} PatientReading;

/*
 * Educational simulation only. Values are generated test data, not sensor
 * measurements and not suitable for diagnosis or patient-care decisions.
 * Thresholds below are demonstration placeholders, not clinical limits.
 */
void PatientSimulation_Init(void);
PatientReading PatientSimulation_Next(void);
const char *PatientSimulation_StatusText(PatientStatus status);

#endif
