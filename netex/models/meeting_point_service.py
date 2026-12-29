from __future__ import annotations

from dataclasses import dataclass, field

from .meeting_point_service_version_structure import (
    MeetingPointServiceVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class MeetingPointService(MeetingPointServiceVersionStructure):
    """
    Specialisation of CUSTOMER SERVICE for meeting points (provides
    characteristics like description, label, etc.).
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
