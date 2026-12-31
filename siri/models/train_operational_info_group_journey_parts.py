from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.journey_part_info_structure import JourneyPartInfoStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class TrainOperationalInfoGroupJourneyParts:
    """
    :ivar journey_part_info: Information about Parts of JOURNEY (since
        SIRI 2.0)
    """

    class Meta:
        global_type = False

    journey_part_info: list[JourneyPartInfoStructure] = field(
        default_factory=list,
        metadata={
            "name": "JourneyPartInfo",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "min_occurs": 1,
        },
    )
