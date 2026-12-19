from __future__ import annotations

from dataclasses import dataclass, field

from travelport.models.type_specific_time_3 import TypeSpecificTime3
from travelport.models.type_time_range_3 import TypeTimeRange3

__NAMESPACE__ = "http://www.travelport.com/schema/common_v33_0"


@dataclass(kw_only=True)
class TypeTimeSpec3:
    """
    Specifies times as either specific times, or a time range.

    Parameters
    ----------
    time_range
    specific_time
    preferred_time
        Specifies a time that would be preferred within the time range
        specified.
    """

    class Meta:
        name = "typeTimeSpec"

    time_range: TypeTimeRange3 | None = field(
        default=None,
        metadata={
            "name": "TimeRange",
            "type": "Element",
            "namespace": "http://www.travelport.com/schema/common_v33_0",
        },
    )
    specific_time: TypeSpecificTime3 | None = field(
        default=None,
        metadata={
            "name": "SpecificTime",
            "type": "Element",
            "namespace": "http://www.travelport.com/schema/common_v33_0",
        },
    )
    preferred_time: str | None = field(
        default=None,
        metadata={
            "name": "PreferredTime",
            "type": "Attribute",
        },
    )
