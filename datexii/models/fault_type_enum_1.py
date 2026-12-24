from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/faultAndStatus"


class FaultTypeEnum1(StrEnum):
    INTERNAL_COMMUNICATION_FAULT = "internalCommunicationFault"
    COMPONENT_FAULT = "componentFault"
    CONFIGURATION_ERROR = "configurationError"
    DISCONNECTED = "disconnected"
    ELECTRONICS_FAULT = "electronicsFault"
    GENERAL_SYSTEM_ERROR = "generalSystemError"
    HARDWARE_FAULT = "hardwareFault"
    CONTROL_FAULT = "controlFault"
    INTERMITTENTLY_WORKING = "intermittentlyWorking"
    MECHANICAL_FAULT = "mechanicalFault"
    NOT_WORKING = "notWorking"
    OPERATING_SYSTEM_FAULT = "operatingSystemFault"
    POWER_FAILURE = "powerFailure"
    SECURITY_FAULT = "securityFault"
    SOFTWARE_FAULT = "softwareFault"
    SYNCHRONIZATION_FAULT = "synchronizationFault"
    TIME_OR_CLOCK_FAULT = "timeOrClockFault"
    UNSPECIFIED_FAULT = "unspecifiedFault"
    UNKNOWN_FAULT = "unknownFault"
    OTHER_FAULT = "otherFault"
    EXTENDED = "_extended"
