from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDuration

from siri.models.change_model_enumeration import ChangeModelEnumeration
from siri.models.point_in_journey_pattern_ref import PointInJourneyPatternRef

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class RelativeTime:
    """
    :ivar from_point_in_journey_pattern_ref: Point from which the change
        occurs (included)
    :ivar offset: Offset, positive or negative, to be applied to all
        PASSING TIME of the DATED VEHICLE JOURNEY from the specified
        POINT IN JOURNEY PATTERN
    :ivar change_model:
    """

    from_point_in_journey_pattern_ref: PointInJourneyPatternRef | None = field(
        default=None,
        metadata={
            "name": "FromPointInJourneyPatternRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    offset: XmlDuration = field(
        metadata={
            "name": "Offset",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        }
    )
    change_model: ChangeModelEnumeration | None = field(
        default=None,
        metadata={
            "name": "ChangeModel",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "empty_value": "minimal",
        },
    )
