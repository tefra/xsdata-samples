from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_anim_lvl import CtAnimLvl
from ooxml.models.ct_anim_one import CtAnimOne
from ooxml.models.ct_bullet_enabled import CtBulletEnabled
from ooxml.models.ct_child_max import CtChildMax
from ooxml.models.ct_child_pref import CtChildPref
from ooxml.models.ct_direction import CtDirection
from ooxml.models.ct_hier_branch_style import CtHierBranchStyle
from ooxml.models.ct_org_chart import CtOrgChart
from ooxml.models.ct_resize_handles import CtResizeHandles

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/diagram"


@dataclass(kw_only=True)
class CtLayoutVariablePropertySet:
    class Meta:
        name = "CT_LayoutVariablePropertySet"

    org_chart: CtOrgChart | None = field(
        default=None,
        metadata={
            "name": "orgChart",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/diagram",
        },
    )
    ch_max: CtChildMax | None = field(
        default=None,
        metadata={
            "name": "chMax",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/diagram",
        },
    )
    ch_pref: CtChildPref | None = field(
        default=None,
        metadata={
            "name": "chPref",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/diagram",
        },
    )
    bullet_enabled: CtBulletEnabled | None = field(
        default=None,
        metadata={
            "name": "bulletEnabled",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/diagram",
        },
    )
    dir: CtDirection | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/diagram",
        },
    )
    hier_branch: CtHierBranchStyle | None = field(
        default=None,
        metadata={
            "name": "hierBranch",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/diagram",
        },
    )
    anim_one: CtAnimOne | None = field(
        default=None,
        metadata={
            "name": "animOne",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/diagram",
        },
    )
    anim_lvl: CtAnimLvl | None = field(
        default=None,
        metadata={
            "name": "animLvl",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/diagram",
        },
    )
    resize_handles: CtResizeHandles | None = field(
        default=None,
        metadata={
            "name": "resizeHandles",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/diagram",
        },
    )
