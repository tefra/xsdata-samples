from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.timetable_type_enumeration import TimetableTypeEnumeration

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class TimetableType:
    """
    Timetable type - TPEG Pti033.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"

    value: TimetableTypeEnumeration = field(
        default=TimetableTypeEnumeration.UNKNOWN
    )
