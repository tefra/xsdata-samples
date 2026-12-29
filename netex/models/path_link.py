from __future__ import annotations

from dataclasses import dataclass, field

from .site_path_link_version_structure import SitePathLinkVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class PathLink(SitePathLinkVersionStructure):
    """
    DEPRECATED - use SITE PATH LINK.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
