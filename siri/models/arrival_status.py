from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.call_status_enumeration import CallStatusEnumeration

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class ArrivalStatus:
    """
    Classification of the timeliness of the visit according to a fixed list
    of values.

    If not specified, same as DepartureStatus.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"

    value: CallStatusEnumeration = field()
