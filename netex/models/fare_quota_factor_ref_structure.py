from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_fare_quota_factor_ref_structure_type import (
    NameOfClassFareQuotaFactorRefStructureType,
)
from .quality_structure_factor_ref_structure import (
    QualityStructureFactorRefStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class FareQuotaFactorRefStructure(QualityStructureFactorRefStructure):
    name_of_ref_class: NameOfClassFareQuotaFactorRefStructureType = field(
        default=NameOfClassFareQuotaFactorRefStructureType.FARE_QUOTA_FACTOR,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
