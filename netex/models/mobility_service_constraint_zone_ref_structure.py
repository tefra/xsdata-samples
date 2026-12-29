from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_mobility_service_constraint_zone_ref_structure_type import (
    NameOfClassMobilityServiceConstraintZoneRefStructureType,
)
from .zone_ref_structure import ZoneRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class MobilityServiceConstraintZoneRefStructure(ZoneRefStructure):
    """
    Type for Reference to an MOBILITY SERVICE CONSTRAINT ZONE.

    Left untyped so as to avoid forwards dependency.

    Attributes:
        name_of_ref_class: Automatic reference class for
            MobilityServiceConstraintZoneRefStructure
    """

    name_of_ref_class: NameOfClassMobilityServiceConstraintZoneRefStructureType = field(
        default=NameOfClassMobilityServiceConstraintZoneRefStructureType.MOBILITY_SERVICE_CONSTRAINT_ZONE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
