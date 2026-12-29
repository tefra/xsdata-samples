from __future__ import annotations

from dataclasses import dataclass, field

from .fare_unit_ref_structure import FareUnitRefStructure
from .name_of_class_geographical_unit_ref_structure_type import (
    NameOfClassGeographicalUnitRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class GeographicalUnitRefStructure(FareUnitRefStructure):
    """
    Type for Reference to a GEOGRAPHICAL UNIT.

    Attributes:
        name_of_ref_class: Automatic reference class for
            GeographicalUnitRefStructure
    """

    name_of_ref_class: NameOfClassGeographicalUnitRefStructureType = field(
        default=NameOfClassGeographicalUnitRefStructureType.GEOGRAPHICAL_UNIT,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
