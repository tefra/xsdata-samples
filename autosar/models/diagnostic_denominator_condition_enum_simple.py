from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


class DiagnosticDenominatorConditionEnumSimple(StrEnum):
    """
    :cvar VALUE_500_MILES: Condition based on definition of 500miles
        conditions as defined for OBD2.
    :cvar COLDSTART: Condition based on definition of "cold start" as
        defined for EU5+
    :cvar CSERS: Conditions based on the "Cold start emission reduction
        strategy" denominator
    :cvar EVAP: Condition based on definition of "EVAP" conditions as
        defined for OBD2.
    :cvar EVAPPURGEFLOW: Conditions based on the "EVAP purge flow"
        denominator.
    :cvar INDIVIDUAL: condition based on definition of individual
        requirements.
    :cvar OBD: Condition based on definition of OBD requirements.
    """

    VALUE_500_MILES = "-500-MILES"
    COLDSTART = "COLDSTART"
    CSERS = "CSERS"
    EVAP = "EVAP"
    EVAPPURGEFLOW = "EVAPPURGEFLOW"
    INDIVIDUAL = "INDIVIDUAL"
    OBD = "OBD"
