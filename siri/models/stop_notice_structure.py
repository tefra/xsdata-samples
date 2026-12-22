from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.abstract_required_identified_item_structure import (
    AbstractRequiredIdentifiedItemStructure,
)
from siri.models.extensions_1 import Extensions1
from siri.models.monitoring_ref_structure import MonitoringRefStructure
from siri.models.natural_language_string_structure import (
    NaturalLanguageStringStructure,
)
from siri.models.situation_ref import SituationRef
from siri.models.stop_point_ref import StopPointRef

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class StopNoticeStructure(AbstractRequiredIdentifiedItemStructure):
    """
    Type for Notice for stop.

    :ivar monitoring_ref: Reference to a stop monitoring point to which
        SITUATION applies.
    :ivar stop_point_ref:
    :ivar situation_ref:
    :ivar stop_note: Text associated with Stop (since SIRI 2.0)
    :ivar extensions:
    """

    monitoring_ref: MonitoringRefStructure = field(
        metadata={
            "name": "MonitoringRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        }
    )
    stop_point_ref: StopPointRef | None = field(
        default=None,
        metadata={
            "name": "StopPointRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    situation_ref: list[SituationRef] = field(
        default_factory=list,
        metadata={
            "name": "SituationRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    stop_note: list[NaturalLanguageStringStructure] = field(
        default_factory=list,
        metadata={
            "name": "StopNote",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    extensions: Extensions1 | None = field(
        default=None,
        metadata={
            "name": "Extensions",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
