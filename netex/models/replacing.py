from __future__ import annotations

from dataclasses import dataclass, field

from .replacing_version_structure import ReplacingVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class Replacing(ReplacingVersionStructure):
    """
    Whether the product can be replaced if lost or stolen.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
