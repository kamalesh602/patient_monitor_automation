#include "patient_simulation.h"

/* Repeatable demonstration sequence; no physical sensor is read. */
static const PatientReading demo_readings[] = {
    { 72U,  98U, 365U, PATIENT_STATUS_NORMAL   },
    { 78U,  97U, 368U, PATIENT_STATUS_NORMAL   },
    { 96U,  95U, 372U, PATIENT_STATUS_WARNING  },
    { 108U, 93U, 378U, PATIENT_STATUS_WARNING  },
    { 124U, 88U, 392U, PATIENT_STATUS_CRITICAL },
    { 84U,  96U, 370U, PATIENT_STATUS_NORMAL   }
};

#define DEMO_READING_COUNT \
    ((uint32_t)(sizeof(demo_readings) / sizeof(demo_readings[0])))

static uint32_t reading_index = 0U;

void PatientSimulation_Init(void)
{
    reading_index = 0U;
}

PatientReading PatientSimulation_Next(void)
{
    PatientReading reading = demo_readings[reading_index];

    reading_index++;
    if (reading_index >= DEMO_READING_COUNT) {
        reading_index = 0U;
    }

    return reading;
}

const char *PatientSimulation_StatusText(PatientStatus status)
{
    switch (status) {
        case PATIENT_STATUS_NORMAL:
            return "NORMAL";
        case PATIENT_STATUS_WARNING:
            return "WARNING";
        case PATIENT_STATUS_CRITICAL:
            return "CRITICAL";
        default:
            return "UNKNOWN";
    }
}
