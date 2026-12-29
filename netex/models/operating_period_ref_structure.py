from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_operating_period_ref_structure_type import (
    NameOfClassOperatingPeriodRefStructureType,
)
from .version_of_object_ref_structure import VersionOfObjectRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class OperatingPeriodRefStructure(VersionOfObjectRefStructure):
    """
    Type for a reference to an OPERATING PERIOD.

    Attributes:
        name_of_ref_class: Automatic reference class for
            OperatingPeriodRefStructure
    """

    name_of_ref_class: NameOfClassOperatingPeriodRefStructureType = field(
        default=NameOfClassOperatingPeriodRefStructureType.OPERATING_PERIOD,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
