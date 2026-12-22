from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDateTime, XmlTime

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class StopPointStatusTimeScope:
    """
    :ivar from_date_time:
    :ivar upto_date_time:
    :ivar from_time_offset: If FromTimeOffset is provided UptoTimeOffset
        must also be provided. If provided these two values further
        restricts the control action to only apply during part of each
        day that is within FromDateTime - UptoDateTime period.
    :ivar upto_time_offset: If the value of UptoTimeOffset is less than
        FromTimeOffset it should be interpreted as being on the
        following date.
    """

    from_date_time: XmlDateTime = field(
        metadata={
            "name": "FromDateTime",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        }
    )
    upto_date_time: XmlDateTime = field(
        metadata={
            "name": "UptoDateTime",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        }
    )
    from_time_offset: XmlTime | None = field(
        default=None,
        metadata={
            "name": "FromTimeOffset",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    upto_time_offset: XmlTime | None = field(
        default=None,
        metadata={
            "name": "UptoTimeOffset",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
