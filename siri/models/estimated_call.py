from __future__ import annotations

from dataclasses import dataclass

from siri.models.estimated_call_structure import EstimatedCallStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class EstimatedCall(EstimatedCallStructure):
    """
    Ordered sequence of SCHEDULED STOP POINTs called at by the VEHICLE
    JOURNEY.

    If IsCompleteStopSequence is false, may be just those stops that are
    altered.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"
