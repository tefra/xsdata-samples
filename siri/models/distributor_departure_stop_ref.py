from __future__ import annotations

from dataclasses import dataclass

from siri.models.stop_point_ref_structure import StopPointRefStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class DistributorDepartureStopRef(StopPointRefStructure):
    """
    SCHEDULED STOP POINT at which distributor journet departs. (since SIRI
    2.0).
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"
