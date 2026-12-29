from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_area3_dchart import CtArea3Dchart
from ooxml.models.ct_area_chart import CtAreaChart
from ooxml.models.ct_bar3_dchart import CtBar3Dchart
from ooxml.models.ct_bar_chart import CtBarChart
from ooxml.models.ct_bubble_chart import CtBubbleChart
from ooxml.models.ct_cat_ax import CtCatAx
from ooxml.models.ct_date_ax import CtDateAx
from ooxml.models.ct_doughnut_chart import CtDoughnutChart
from ooxml.models.ct_dtable import CtDtable
from ooxml.models.ct_extension_list_1 import CtExtensionList1
from ooxml.models.ct_layout import CtLayout
from ooxml.models.ct_line3_dchart import CtLine3Dchart
from ooxml.models.ct_line_chart import CtLineChart
from ooxml.models.ct_of_pie_chart import CtOfPieChart
from ooxml.models.ct_pie3_dchart import CtPie3Dchart
from ooxml.models.ct_pie_chart import CtPieChart
from ooxml.models.ct_radar_chart import CtRadarChart
from ooxml.models.ct_scatter_chart import CtScatterChart
from ooxml.models.ct_ser_ax import CtSerAx
from ooxml.models.ct_shape_properties import CtShapeProperties
from ooxml.models.ct_stock_chart import CtStockChart
from ooxml.models.ct_surface3_dchart import CtSurface3Dchart
from ooxml.models.ct_surface_chart import CtSurfaceChart
from ooxml.models.ct_val_ax import CtValAx

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/chart"


@dataclass(kw_only=True)
class CtPlotArea:
    class Meta:
        name = "CT_PlotArea"

    layout: CtLayout | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
        },
    )
    choice: list[
        CtAreaChart
        | CtArea3Dchart
        | CtLineChart
        | CtLine3Dchart
        | CtStockChart
        | CtRadarChart
        | CtScatterChart
        | CtPieChart
        | CtPie3Dchart
        | CtDoughnutChart
        | CtBarChart
        | CtBar3Dchart
        | CtOfPieChart
        | CtSurfaceChart
        | CtSurface3Dchart
        | CtBubbleChart
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "areaChart",
                    "type": CtAreaChart,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
                },
                {
                    "name": "area3DChart",
                    "type": CtArea3Dchart,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
                },
                {
                    "name": "lineChart",
                    "type": CtLineChart,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
                },
                {
                    "name": "line3DChart",
                    "type": CtLine3Dchart,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
                },
                {
                    "name": "stockChart",
                    "type": CtStockChart,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
                },
                {
                    "name": "radarChart",
                    "type": CtRadarChart,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
                },
                {
                    "name": "scatterChart",
                    "type": CtScatterChart,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
                },
                {
                    "name": "pieChart",
                    "type": CtPieChart,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
                },
                {
                    "name": "pie3DChart",
                    "type": CtPie3Dchart,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
                },
                {
                    "name": "doughnutChart",
                    "type": CtDoughnutChart,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
                },
                {
                    "name": "barChart",
                    "type": CtBarChart,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
                },
                {
                    "name": "bar3DChart",
                    "type": CtBar3Dchart,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
                },
                {
                    "name": "ofPieChart",
                    "type": CtOfPieChart,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
                },
                {
                    "name": "surfaceChart",
                    "type": CtSurfaceChart,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
                },
                {
                    "name": "surface3DChart",
                    "type": CtSurface3Dchart,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
                },
                {
                    "name": "bubbleChart",
                    "type": CtBubbleChart,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
                },
            ),
            "min_occurs": 1,
        },
    )
    choice_1: list[CtValAx | CtCatAx | CtDateAx | CtSerAx] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "valAx",
                    "type": CtValAx,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
                },
                {
                    "name": "catAx",
                    "type": CtCatAx,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
                },
                {
                    "name": "dateAx",
                    "type": CtDateAx,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
                },
                {
                    "name": "serAx",
                    "type": CtSerAx,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
                },
            ),
        },
    )
    d_table: CtDtable | None = field(
        default=None,
        metadata={
            "name": "dTable",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
        },
    )
    sp_pr: CtShapeProperties | None = field(
        default=None,
        metadata={
            "name": "spPr",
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
