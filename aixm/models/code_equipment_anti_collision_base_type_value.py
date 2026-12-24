from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


class CodeEquipmentAntiCollisionBaseTypeValue(StrEnum):
    ACAS_I = "ACAS_I"
    ACAS_II = "ACAS_II"
    GPWS = "GPWS"
