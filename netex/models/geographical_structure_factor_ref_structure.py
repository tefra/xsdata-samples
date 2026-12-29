from __future__ import annotations

from dataclasses import dataclass, field

from .fare_structure_factor_ref_structure import (
    FareStructureFactorRefStructure,
)
from .name_of_class_geographical_structure_factor_ref_structure_type import (
    NameOfClassGeographicalStructureFactorRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class GeographicalStructureFactorRefStructure(FareStructureFactorRefStructure):
    """
    Type for Reference to a GEOGRAPHICAL STRUCTURE FACTOR.

    Attributes:
        name_of_ref_class: Automatic reference class for
            GeographicalStructureFactorRefStructure
    """

    name_of_ref_class: NameOfClassGeographicalStructureFactorRefStructureType = field(
        default=NameOfClassGeographicalStructureFactorRefStructureType.GEOGRAPHICAL_STRUCTURE_FACTOR,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
