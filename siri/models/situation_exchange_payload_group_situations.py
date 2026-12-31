from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.pt_situation_element_structure import (
    PtSituationElementStructure,
)
from siri.models.road_situation_element import RoadSituationElement

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class SituationExchangePayloadGroupSituations:
    """
    :ivar pt_situation_element: Description of a SITUATION.
    :ivar road_situation_element:
    """

    class Meta:
        global_type = False

    pt_situation_element: list[PtSituationElementStructure] = field(
        default_factory=list,
        metadata={
            "name": "PtSituationElement",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    road_situation_element: list[RoadSituationElement] = field(
        default_factory=list,
        metadata={
            "name": "RoadSituationElement",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
