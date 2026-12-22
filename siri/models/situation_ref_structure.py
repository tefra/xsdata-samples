from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.situation_full_ref import SituationFullRef
from siri.models.situation_simple_ref import SituationSimpleRef

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class SituationRefStructure:
    """
    Type for reference to a SITUATION.

    :ivar situation_simple_ref:
    :ivar situation_full_ref: Reference to a SITUATION. Elements of
        SITUATION identifier are expressed as atomic elements.
    """

    situation_simple_ref: SituationSimpleRef | None = field(
        default=None,
        metadata={
            "name": "SituationSimpleRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    situation_full_ref: SituationFullRef | None = field(
        default=None,
        metadata={
            "name": "SituationFullRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
