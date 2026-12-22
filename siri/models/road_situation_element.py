from __future__ import annotations

from dataclasses import dataclass

from siri.models.road_situation_element_structure import (
    RoadSituationElementStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class RoadSituationElement(RoadSituationElementStructure):
    """
    Type for individual PT incident.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"
