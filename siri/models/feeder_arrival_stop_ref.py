from __future__ import annotations

from dataclasses import dataclass

from siri.models.stop_point_ref_structure import StopPointRefStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class FeederArrivalStopRef(StopPointRefStructure):
    """
    SCHEDULED STOP POINT at which feeder journey arrives. (since SIRI 2.0).
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"
