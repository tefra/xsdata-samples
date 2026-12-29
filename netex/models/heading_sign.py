from __future__ import annotations

from dataclasses import dataclass, field

from .heading_sign_structure import HeadingSignStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class HeadingSign(HeadingSignStructure):
    """
    Specialisation of SIGN EQUIPMENT for headings providing information
    like direction name, line name, etc.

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
