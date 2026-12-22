from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.abstract_call_structure import AbstractCallStructure
from siri.models.aimed_arrival_time import AimedArrivalTime
from siri.models.aimed_departure_time import AimedDepartureTime

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class RelatedCallStructure(AbstractCallStructure):
    """
    The JOURNEY RELATION refers to this CALL. (since SIRI 2.1).
    """

    aimed_departure_time: AimedDepartureTime | None = field(
        default=None,
        metadata={
            "name": "AimedDepartureTime",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    aimed_arrival_time: AimedArrivalTime | None = field(
        default=None,
        metadata={
            "name": "AimedArrivalTime",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
