from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_fare_demand_factor_ref_structure_type import (
    NameOfClassFareDemandFactorRefStructureType,
)
from .quality_structure_factor_ref_structure import (
    QualityStructureFactorRefStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class FareDemandFactorRefStructure(QualityStructureFactorRefStructure):
    """
    Type for Reference to a FARE DEMAND FACTOR.

    Attributes:
        name_of_ref_class: Automatic reference class for
            FareDemandFactorRefStructure
    """

    name_of_ref_class: NameOfClassFareDemandFactorRefStructureType = field(
        default=NameOfClassFareDemandFactorRefStructureType.FARE_DEMAND_FACTOR,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
