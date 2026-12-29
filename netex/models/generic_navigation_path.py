from __future__ import annotations

from dataclasses import dataclass, field

from .generic_navigation_path_version_structure import (
    GenericNavigationPathVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class GenericNavigationPath(GenericNavigationPathVersionStructure):
    """
    A designated path between two places.

    May include an ordered sequence of PATH LINKs. +v2.0.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
