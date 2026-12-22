from __future__ import annotations

from dataclasses import dataclass

from siri.models.recorded_call_structure import RecordedCallStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class RecordedCall(RecordedCallStructure):
    """
    Ordered sequence of SCHEDULED STOP POINTs called at by the VEHICLE
    JOURNEY.

    Only used if observed stop data is being recorded. (SIRI 2.0).
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"
