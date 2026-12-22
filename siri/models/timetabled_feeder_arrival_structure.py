from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDateTime

from siri.models.abstract_feeder_item_structure import (
    AbstractFeederItemStructure,
)
from siri.models.extensions_1 import Extensions1
from siri.models.interchange_journey_structure import (
    InterchangeJourneyStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class TimetabledFeederArrivalStructure(AbstractFeederItemStructure):
    """
    Type for incoming visit by feeder journey to SERVICE JOURNEY
    NTERCHANGE.

    :ivar feeder_journey: Information about the feeder journey.
    :ivar aimed_arrival_time: Planned arrival time at the connection
        point.
    :ivar extensions:
    """

    feeder_journey: InterchangeJourneyStructure = field(
        metadata={
            "name": "FeederJourney",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        }
    )
    aimed_arrival_time: XmlDateTime = field(
        metadata={
            "name": "AimedArrivalTime",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        }
    )
    extensions: Extensions1 | None = field(
        default=None,
        metadata={
            "name": "Extensions",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
