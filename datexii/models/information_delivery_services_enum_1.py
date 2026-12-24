from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/common"


class InformationDeliveryServicesEnum1(StrEnum):
    ANY_GENERAL_DELIVERY_SERVICE = "anyGeneralDeliveryService"
    SAFETY_SERVICES = "safetyServices"
    VMS = "vms"
    EXTENDED = "_extended"
