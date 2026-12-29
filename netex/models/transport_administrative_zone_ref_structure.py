from __future__ import annotations

from dataclasses import dataclass, field

from .administrative_zone_ref_structure import AdministrativeZoneRefStructure
from .name_of_class_transport_administrative_zone_ref_structure_type import (
    NameOfClassTransportAdministrativeZoneRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TransportAdministrativeZoneRefStructure(AdministrativeZoneRefStructure):
    """
    Type for a reference to a TRANSPORT ADMINISTRATIVE ZONE.

    Attributes:
        name_of_ref_class: Automatic reference class for
            TransportAdministrativeZoneRefStructure
    """

    name_of_ref_class: NameOfClassTransportAdministrativeZoneRefStructureType = field(
        default=NameOfClassTransportAdministrativeZoneRefStructureType.TRANSPORT_ADMINISTRATIVE_ZONE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
