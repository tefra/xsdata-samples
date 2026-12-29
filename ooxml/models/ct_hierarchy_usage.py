from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtHierarchyUsage:
    class Meta:
        name = "CT_HierarchyUsage"

    hierarchy_usage: int = field(
        metadata={
            "name": "hierarchyUsage",
            "type": "Attribute",
        }
    )
