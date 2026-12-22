from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDateTime

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class AimedDepartureTime:
    """
    Target departure time of VEHICLE from stop according to latest working
    timetable.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"

    value: XmlDateTime = field()
