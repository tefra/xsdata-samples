from __future__ import annotations

from dataclasses import dataclass, field

from .responsibility_set_version_structure import (
    ResponsibilitySetVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ResponsibilitySet(ResponsibilitySetVersionStructure):
    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
