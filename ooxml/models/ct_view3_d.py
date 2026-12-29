from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_boolean_2 import CtBoolean2
from ooxml.models.ct_depth_percent import CtDepthPercent
from ooxml.models.ct_extension_list_1 import CtExtensionList1
from ooxml.models.ct_hpercent import CtHpercent
from ooxml.models.ct_perspective import CtPerspective
from ooxml.models.ct_rot_x import CtRotX
from ooxml.models.ct_rot_y import CtRotY

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/chart"


@dataclass(kw_only=True)
class CtView3D:
    class Meta:
        name = "CT_View3D"

    rot_x: CtRotX | None = field(
        default=None,
        metadata={
            "name": "rotX",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
        },
    )
    h_percent: CtHpercent | None = field(
        default=None,
        metadata={
            "name": "hPercent",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
        },
    )
    rot_y: CtRotY | None = field(
        default=None,
        metadata={
            "name": "rotY",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
        },
    )
    depth_percent: CtDepthPercent | None = field(
        default=None,
        metadata={
            "name": "depthPercent",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
        },
    )
    r_ang_ax: CtBoolean2 | None = field(
        default=None,
        metadata={
            "name": "rAngAx",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
        },
    )
    perspective: CtPerspective | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
        },
    )
    ext_lst: CtExtensionList1 | None = field(
        default=None,
        metadata={
            "name": "extLst",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
        },
    )
