from __future__ import annotations

from dataclasses import dataclass, field

from .assistance_service_version_structure import (
    AssistanceServiceVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class AssistanceService(AssistanceServiceVersionStructure):
    """
    Specialisation of LOCAL SERVICE for ASSISTANCE providing information
    like language, accessibility trained staff, etc.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
