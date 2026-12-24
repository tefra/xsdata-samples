from __future__ import annotations

from dataclasses import dataclass, field

from .operational_context_version_structure import (
    OperationalContextVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class OperationalContext(OperationalContextVersionStructure):
    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
