from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/afirEnergyInfrastructure"


class VehicleToGridCommunicationTypeEnum2(StrEnum):
    NONE = "none"
    ISO15118 = "iso15118"
    IEC619802 = "iec619802"
    OTHER = "other"
    UNKNOWN = "unknown"
    EXTENDED = "_extended"
