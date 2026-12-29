from __future__ import annotations

from dataclasses import dataclass

from .emv_card_ref_structure import EmvCardRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class EmvCardRef(EmvCardRefStructure):
    """
    Reference to a EMV CARD. +v1.2.2.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"
