from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDateTime

from siri.models.timeband_structure import TimebandStructure

__NAMESPACE__ = "http://www.ifopt.org.uk/ifopt"


@dataclass(kw_only=True)
class ValidityConditionStructure:
    """
    Type for a validity condition.

    :ivar from_date_time: The (inclusive) start date and time.
    :ivar to_date_time: The (inclusive) end time. If omitted, the range
        end is open-ended, that is, it should be interpreted as
        "forever".
    :ivar day_type: Day type for which timeband applies. If absent all
        day types in context.
    :ivar timebands: Any timebands which further qualify the validity
        condition.
    """

    from_date_time: XmlDateTime | None = field(
        default=None,
        metadata={
            "name": "FromDateTime",
            "type": "Element",
            "namespace": "http://www.ifopt.org.uk/ifopt",
        },
    )
    to_date_time: XmlDateTime | None = field(
        default=None,
        metadata={
            "name": "ToDateTime",
            "type": "Element",
            "namespace": "http://www.ifopt.org.uk/ifopt",
        },
    )
    day_type: str | None = field(
        default=None,
        metadata={
            "name": "DayType",
            "type": "Element",
            "namespace": "http://www.ifopt.org.uk/ifopt",
        },
    )
    timebands: list[ValidityConditionStructure.Timebands] = field(
        default_factory=list,
        metadata={
            "name": "Timebands",
            "type": "Element",
            "namespace": "http://www.ifopt.org.uk/ifopt",
        },
    )

    @dataclass(kw_only=True)
    class Timebands:
        """
        :ivar timeband: Timeband during which element is available or in
            effect.
        """

        timeband: TimebandStructure = field(
            metadata={
                "name": "Timeband",
                "type": "Element",
                "namespace": "http://www.ifopt.org.uk/ifopt",
            }
        )
