from __future__ import annotations

from dataclasses import dataclass, field

from .data_managed_object_view_structure import DataManagedObjectViewStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class PassingTimeViewStructure(DataManagedObjectViewStructure):
    """
    Type for Simplified TARGET PASSING TIME.

    Attributes:
        day_offset: Number of days after the starting departure time of
            the journey if not same calendar day. Default is 0 for same
            day.
    """

    class Meta:
        name = "PassingTime_ViewStructure"

    day_offset: int | None = field(
        default=None,
        metadata={
            "name": "DayOffset",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "0",
        },
    )
