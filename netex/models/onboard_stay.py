from __future__ import annotations

from dataclasses import dataclass, field

from .onboard_stay_versioned_chlld_structure import (
    OnboardStayVersionedChlldStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class OnboardStay(OnboardStayVersionedChlldStructure):
    """
    Boarding permission to board early or stay on board late.

    Attributes:
        id: Identifier of ENTITY.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
