from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_hier_branch_style import StHierBranchStyle

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/diagram"


@dataclass(kw_only=True)
class CtHierBranchStyle:
    class Meta:
        name = "CT_HierBranchStyle"

    val: StHierBranchStyle = field(
        default=StHierBranchStyle.STD,
        metadata={
            "type": "Attribute",
        },
    )
