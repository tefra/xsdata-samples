from __future__ import annotations

from dataclasses import dataclass

from siri.models.stop_point_ref_structure import StopPointRefStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class StopPointRef(StopPointRefStructure):
    """
    Reference to a SCHEDULED STOP POINT.

    Reference to a STOP POINT.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"
