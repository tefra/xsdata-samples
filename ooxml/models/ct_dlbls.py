from __future__ import annotations

from dataclasses import dataclass, field
from typing import ForwardRef

from ooxml.models.ct_boolean_2 import CtBoolean2
from ooxml.models.ct_chart_lines import CtChartLines
from ooxml.models.ct_dlbl import CtDlbl
from ooxml.models.ct_dlbl_pos import CtDlblPos
from ooxml.models.ct_extension_list_1 import CtExtensionList1
from ooxml.models.ct_num_fmt_1 import CtNumFmt1
from ooxml.models.ct_shape_properties import CtShapeProperties
from ooxml.models.ct_text_body import CtTextBody

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/chart"


@dataclass(kw_only=True)
class CtDlbls:
    class Meta:
        name = "CT_DLbls"

    d_lbl: list[CtDlbl] = field(
        default_factory=list,
        metadata={
            "name": "dLbl",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
        },
    )
    choice: list[
        CtDlbls.Delete
        | CtNumFmt1
        | CtShapeProperties
        | CtTextBody
        | CtDlblPos
        | CtDlbls.ShowLegendKey
        | CtDlbls.ShowVal
        | CtDlbls.ShowCatName
        | CtDlbls.ShowSerName
        | CtDlbls.ShowPercent
        | CtDlbls.ShowBubbleSize
        | str
        | CtDlbls.ShowLeaderLines
        | CtChartLines
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "delete",
                    "type": ForwardRef("CtDlbls.Delete"),
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
                },
                {
                    "name": "numFmt",
                    "type": CtNumFmt1,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
                },
                {
                    "name": "spPr",
                    "type": CtShapeProperties,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
                },
                {
                    "name": "txPr",
                    "type": CtTextBody,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
                },
                {
                    "name": "dLblPos",
                    "type": CtDlblPos,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
                },
                {
                    "name": "showLegendKey",
                    "type": ForwardRef("CtDlbls.ShowLegendKey"),
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
                },
                {
                    "name": "showVal",
                    "type": ForwardRef("CtDlbls.ShowVal"),
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
                },
                {
                    "name": "showCatName",
                    "type": ForwardRef("CtDlbls.ShowCatName"),
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
                },
                {
                    "name": "showSerName",
                    "type": ForwardRef("CtDlbls.ShowSerName"),
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
                },
                {
                    "name": "showPercent",
                    "type": ForwardRef("CtDlbls.ShowPercent"),
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
                },
                {
                    "name": "showBubbleSize",
                    "type": ForwardRef("CtDlbls.ShowBubbleSize"),
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
                },
                {
                    "name": "separator",
                    "type": str,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
                },
                {
                    "name": "showLeaderLines",
                    "type": ForwardRef("CtDlbls.ShowLeaderLines"),
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
                },
                {
                    "name": "leaderLines",
                    "type": CtChartLines,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
                },
            ),
            "max_occurs": 13,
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

    @dataclass(kw_only=True)
    class Delete(CtBoolean2):
        pass

    @dataclass(kw_only=True)
    class ShowLegendKey(CtBoolean2):
        pass

    @dataclass(kw_only=True)
    class ShowVal(CtBoolean2):
        pass

    @dataclass(kw_only=True)
    class ShowCatName(CtBoolean2):
        pass

    @dataclass(kw_only=True)
    class ShowSerName(CtBoolean2):
        pass

    @dataclass(kw_only=True)
    class ShowPercent(CtBoolean2):
        pass

    @dataclass(kw_only=True)
    class ShowBubbleSize(CtBoolean2):
        pass

    @dataclass(kw_only=True)
    class ShowLeaderLines(CtBoolean2):
        pass
