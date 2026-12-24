from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.condition_2 import Condition2
from datexii.models.extension_type import ExtensionType

__NAMESPACE__ = "http://datex2.eu/schema/3/reroutingManagementEnhanced"


@dataclass(kw_only=True)
class OccupantCondition2(Condition2):
    class Meta:
        name = "OccupantCondition"

    disabled_with_permit: bool | None = field(
        default=None,
        metadata={
            "name": "disabledWithPermit",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/reroutingManagementEnhanced",
        },
    )
    number_of_occupants: int | None = field(
        default=None,
        metadata={
            "name": "numberOfOccupants",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/reroutingManagementEnhanced",
        },
    )
    occupant_condition_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_occupantConditionExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/reroutingManagementEnhanced",
        },
    )
