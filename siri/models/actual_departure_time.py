from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDateTime

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class ActualDepartureTime:
    """
    Observed time of departure of VEHICLE from stop.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"

    value: XmlDateTime = field()
