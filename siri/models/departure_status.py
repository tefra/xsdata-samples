from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.call_status_enumeration import CallStatusEnumeration

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class DepartureStatus:
    """
    Classification of the timeliness of the departure part of the CALL,
    according to a fixed list of values.

    This may reflect a presentation policy, for example CALLs less than one
    minute behind target time are still classified as on-time. Applications
    may use this to guide their own presentation of times.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"

    value: CallStatusEnumeration = field()
