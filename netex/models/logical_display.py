from __future__ import annotations

from dataclasses import dataclass, field

from .logical_display_version_structure import LogicalDisplayVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class LogicalDisplay(LogicalDisplayVersionStructure):
    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
