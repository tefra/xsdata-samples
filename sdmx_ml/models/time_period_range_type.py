from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDate, XmlDateTime, XmlPeriod

__NAMESPACE__ = "http://www.sdmx.org/resources/sdmxml/schemas/v3_1/structure"


@dataclass(frozen=True, kw_only=True)
class TimePeriodRangeType:
    """
    TimePeriodRangeType defines a time period, and indicates whether it is
    inclusive in a range.

    :ivar value:
    :ivar is_inclusive: The isInclusive attribute, when true, indicates
        that the time period specified is included in the range.
    """

    value: XmlPeriod | XmlDate | XmlDateTime | str = field()
    is_inclusive: bool = field(
        default=True,
        metadata={
            "name": "isInclusive",
            "type": "Attribute",
        },
    )
