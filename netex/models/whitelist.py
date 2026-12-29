from __future__ import annotations

from dataclasses import dataclass, field

from .whitelist_version_structure import WhitelistVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class Whitelist(WhitelistVersionStructure):
    """
    A list of items (TRAVEL DOCUMENTs, CONTRACTs, etc) explicitly approved
    for processing.+v1.1.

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
