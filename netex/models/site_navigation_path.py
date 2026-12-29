from __future__ import annotations

from dataclasses import dataclass, field

from .site_navigation_path_version_structure import (
    SiteNavigationPathVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class SiteNavigationPath(SiteNavigationPathVersionStructure):
    """
    A designated path between two places.

    May include an ordered sequence of PATH LINKs.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
