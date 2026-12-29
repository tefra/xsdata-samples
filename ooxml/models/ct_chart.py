from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_boolean_2 import CtBoolean2
from ooxml.models.ct_disp_blanks_as import CtDispBlanksAs
from ooxml.models.ct_extension_list_1 import CtExtensionList1
from ooxml.models.ct_legend import CtLegend
from ooxml.models.ct_pivot_fmts import CtPivotFmts
from ooxml.models.ct_plot_area import CtPlotArea
from ooxml.models.ct_surface import CtSurface
from ooxml.models.ct_title import CtTitle
from ooxml.models.ct_view3_d import CtView3D

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/chart"


@dataclass(kw_only=True)
class CtChart:
    class Meta:
        name = "CT_Chart"

    title: CtTitle | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
        },
    )
    auto_title_deleted: CtBoolean2 | None = field(
        default=None,
        metadata={
            "name": "autoTitleDeleted",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
        },
    )
    pivot_fmts: CtPivotFmts | None = field(
        default=None,
        metadata={
            "name": "pivotFmts",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
        },
    )
    view3_d: CtView3D | None = field(
        default=None,
        metadata={
            "name": "view3D",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
        },
    )
    floor: CtSurface | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
        },
    )
    side_wall: CtSurface | None = field(
        default=None,
        metadata={
            "name": "sideWall",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
        },
    )
    back_wall: CtSurface | None = field(
        default=None,
        metadata={
            "name": "backWall",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
        },
    )
    plot_area: CtPlotArea = field(
        metadata={
            "name": "plotArea",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
        }
    )
    legend: CtLegend | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
        },
    )
    plot_vis_only: CtBoolean2 | None = field(
        default=None,
        metadata={
            "name": "plotVisOnly",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
        },
    )
    disp_blanks_as: CtDispBlanksAs | None = field(
        default=None,
        metadata={
            "name": "dispBlanksAs",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
        },
    )
    show_dlbls_over_max: CtBoolean2 | None = field(
        default=None,
        metadata={
            "name": "showDLblsOverMax",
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
