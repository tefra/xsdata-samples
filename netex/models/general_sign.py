from __future__ import annotations

from dataclasses import dataclass, field

from .general_sign_structure import GeneralSignStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class GeneralSign(GeneralSignStructure):
    """
    Specialisation of SIGN EQUIPMENT for signs which are not HEADING SIGNs
    nor PLACE SIGNs.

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
