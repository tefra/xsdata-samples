from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from .site_path_junction_version_structure import (
    SitePathJunctionVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class PathJunction(SitePathJunctionVersionStructure):
    """
    DEPRECATED: Use SITE PATH JUNCTION.

    Designated point, inside a SITE ie STOP PLACE or POINT OF INTEREST, at
    which two or more PATH LINKs may connect or branch. -v2.0.

    Attributes:
        path_instructions: Instructions for following PATH LINK. +v2.0
        id:
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    path_instructions: Any = field(
        init=False,
        default=None,
        metadata={
            "type": "Ignore",
        },
    )
    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
