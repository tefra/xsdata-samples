from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


class DiagnosticSovdConfigurationSubtypesEnum(StrEnum):
    DIAGNOSTIC_SOVD_CONFIGURATION = "DIAGNOSTIC-SOVD-CONFIGURATION"
    DIAGNOSTIC_SOVD_CONFIGURATION_BULK_DATA = (
        "DIAGNOSTIC-SOVD-CONFIGURATION-BULK-DATA"
    )
    DIAGNOSTIC_SOVD_CONFIGURATION_PARAMETER = (
        "DIAGNOSTIC-SOVD-CONFIGURATION-PARAMETER"
    )
