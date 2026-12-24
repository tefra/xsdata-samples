from __future__ import annotations

from dataclasses import dataclass, field

from .generic_path_link_version_structure import (
    GenericPathLinkVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class GenericPathLink(GenericPathLinkVersionStructure):
    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
