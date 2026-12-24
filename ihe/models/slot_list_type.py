from __future__ import annotations

from dataclasses import dataclass, field

from ihe.models.slot import Slot

__NAMESPACE__ = "urn:oasis:names:tc:ebxml-regrep:xsd:rim:3.0"


@dataclass(kw_only=True)
class SlotListType:
    slot: list[Slot] = field(
        default_factory=list,
        metadata={
            "name": "Slot",
            "type": "Element",
            "namespace": "urn:oasis:names:tc:ebxml-regrep:xsd:rim:3.0",
        },
    )
