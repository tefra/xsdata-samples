from __future__ import annotations

from dataclasses import dataclass, field

from .site_path_junction_version_structure import (
    SitePathJunctionVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class SitePathJunction(SitePathJunctionVersionStructure):
    """
    A designated point, inside a SITE ie STOP PLACE or POINT OF INTEREST,
    at which two or more PATH LINKs may connect or branch.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
