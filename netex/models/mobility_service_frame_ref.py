from __future__ import annotations

from dataclasses import dataclass

from .mobility_service_frame_ref_structure import (
    MobilityServiceFrameRefStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class MobilityServiceFrameRef(MobilityServiceFrameRefStructure):
    """
    Reference to a MOBILITY SERVICE FRAME.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"
