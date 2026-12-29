from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_usage_validity_period_ref_structure_type import (
    NameOfClassUsageValidityPeriodRefStructureType,
)
from .usage_parameter_ref_structure import UsageParameterRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class UsageValidityPeriodRefStructure(UsageParameterRefStructure):
    """
    Type for Reference to a USAGE VALIDITY PERIOD.

    Attributes:
        name_of_ref_class: Automatic reference class for
            UsageValidityPeriodRefStructure
    """

    name_of_ref_class: NameOfClassUsageValidityPeriodRefStructureType = field(
        default=NameOfClassUsageValidityPeriodRefStructureType.USAGE_VALIDITY_PERIOD,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
