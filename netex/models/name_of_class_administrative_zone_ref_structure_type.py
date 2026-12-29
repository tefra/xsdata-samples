from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassAdministrativeZoneRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    AdministrativeZone.
    """

    ADMINISTRATIVE_ZONE = "AdministrativeZone"
    TRANSPORT_ADMINISTRATIVE_ZONE = "TransportAdministrativeZone"
