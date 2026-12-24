from __future__ import annotations

from dataclasses import dataclass, field

from .smartcard_version_structure import SmartcardVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class Smartcard(SmartcardVersionStructure):
    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
