from __future__ import annotations

from dataclasses import dataclass, field

from .fare_structure_factor_ref_structure import (
    FareStructureFactorRefStructure,
)
from .name_of_class_quality_structure_factor_ref_structure_type import (
    NameOfClassQualityStructureFactorRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class QualityStructureFactorRefStructure(FareStructureFactorRefStructure):
    """
    Type for Reference to a QUALITY STRUCTURE FACTOR.

    Attributes:
        name_of_ref_class: Automatic reference class for
            QualityStructureFactorRefStructure
    """

    name_of_ref_class: NameOfClassQualityStructureFactorRefStructureType = field(
        default=NameOfClassQualityStructureFactorRefStructureType.QUALITY_STRUCTURE_FACTOR,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
