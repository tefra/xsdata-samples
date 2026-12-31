from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .day_type_ref_structure import DayTypeRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class GroupOfServicesCommonGroupDayTypes:
    """
    Attributes:
        day_type_ref: The DAY TYPE of all the services in this group.
    """

    class Meta:
        global_type = False

    day_type_ref: Sequence[DayTypeRefStructure] = field(
        default_factory=list,
        metadata={
            "name": "DayTypeRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "min_occurs": 1,
        },
    )
