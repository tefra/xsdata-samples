from __future__ import annotations

from dataclasses import dataclass, field

from .all_public_transport_modes_enumeration import (
    AllPublicTransportModesEnumeration,
)
from .submode_ref_structure import SubmodeRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ModeRefStructure(SubmodeRefStructure):
    """
    Type for a reference to a MODE and SUBMODE.
    """

    mode: AllPublicTransportModesEnumeration = field(
        metadata={
            "type": "Attribute",
        }
    )
