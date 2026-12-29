from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_operating_period_ref_structure_type import (
    NameOfClassOperatingPeriodRefStructureType,
)
from .operating_period_ref_structure import OperatingPeriodRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class UicOperatingPeriodRefStructure(OperatingPeriodRefStructure):
    """
    Type for a reference to an UIC OPERATING PERIOD.

    Attributes:
        name_of_ref_class: Name of Class of the referenced entity.
            Allows reflection. Fixed for each entity type.
    """

    name_of_ref_class: NameOfClassOperatingPeriodRefStructureType = field(
        default=NameOfClassOperatingPeriodRefStructureType.UIC_OPERATING_PERIOD,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
