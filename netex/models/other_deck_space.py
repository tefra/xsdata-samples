from __future__ import annotations

from dataclasses import dataclass, field

from .other_deck_space_version_structure import OtherDeckSpaceVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class OtherDeckSpace(OtherDeckSpaceVersionStructure):
    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
