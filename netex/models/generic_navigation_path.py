from __future__ import annotations

from dataclasses import dataclass, field

from .generic_navigation_path_version_structure import (
    GenericNavigationPathVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class GenericNavigationPath(GenericNavigationPathVersionStructure):
    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
