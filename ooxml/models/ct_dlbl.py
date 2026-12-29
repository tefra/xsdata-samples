from __future__ import annotations

from dataclasses import dataclass, field
from typing import ForwardRef

from ooxml.models.ct_boolean_2 import CtBoolean2
from ooxml.models.ct_dlbl_pos import CtDlblPos
from ooxml.models.ct_extension_list_1 import CtExtensionList1
from ooxml.models.ct_layout import CtLayout
from ooxml.models.ct_num_fmt_1 import CtNumFmt1
from ooxml.models.ct_shape_properties import CtShapeProperties
from ooxml.models.ct_text_body import CtTextBody
from ooxml.models.ct_tx import CtTx
from ooxml.models.ct_unsigned_int import CtUnsignedInt

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/chart"


@dataclass(kw_only=True)
class CtDlbl:
    class Meta:
        name = "CT_DLbl"

    idx: CtUnsignedInt = field(
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
        }
    )
    choice: list[
        CtDlbl.Delete
        | CtLayout
        | CtTx
        | CtNumFmt1
        | CtShapeProperties
        | CtTextBody
        | CtDlblPos
        | CtDlbl.ShowLegendKey
        | CtDlbl.ShowVal
        | CtDlbl.ShowCatName
        | CtDlbl.ShowSerName
        | CtDlbl.ShowPercent
        | CtDlbl.ShowBubbleSize
        | str
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "delete",
                    "type": ForwardRef("CtDlbl.Delete"),
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
                },
                {
                    "name": "layout",
                    "type": CtLayout,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
                },
                {
                    "name": "tx",
                    "type": CtTx,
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
                    "type": ForwardRef("CtDlbl.ShowLegendKey"),
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
                },
                {
                    "name": "showVal",
                    "type": ForwardRef("CtDlbl.ShowVal"),
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
                },
                {
                    "name": "showCatName",
                    "type": ForwardRef("CtDlbl.ShowCatName"),
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
                },
                {
                    "name": "showSerName",
                    "type": ForwardRef("CtDlbl.ShowSerName"),
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
                },
                {
                    "name": "showPercent",
                    "type": ForwardRef("CtDlbl.ShowPercent"),
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
                },
                {
                    "name": "showBubbleSize",
                    "type": ForwardRef("CtDlbl.ShowBubbleSize"),
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
                },
                {
                    "name": "separator",
                    "type": str,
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
