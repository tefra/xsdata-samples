from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_ax_data_source import CtAxDataSource
from ooxml.models.ct_boolean_2 import CtBoolean2
from ooxml.models.ct_dlbls import CtDlbls
from ooxml.models.ct_dpt import CtDpt
from ooxml.models.ct_err_bars import CtErrBars
from ooxml.models.ct_extension_list_1 import CtExtensionList1
from ooxml.models.ct_num_data_source import CtNumDataSource
from ooxml.models.ct_ser_tx import CtSerTx
from ooxml.models.ct_shape_properties import CtShapeProperties
from ooxml.models.ct_trendline import CtTrendline
from ooxml.models.ct_unsigned_int import CtUnsignedInt

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/chart"


@dataclass(kw_only=True)
class CtBubbleSer:
    class Meta:
        name = "CT_BubbleSer"

    idx: CtUnsignedInt = field(
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
        }
    )
    order: CtUnsignedInt = field(
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
        }
    )
    tx: CtSerTx | None = field(
        default=None,
        metadata={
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
    invert_if_negative: CtBoolean2 | None = field(
        default=None,
        metadata={
            "name": "invertIfNegative",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
        },
    )
    d_pt: list[CtDpt] = field(
        default_factory=list,
        metadata={
            "name": "dPt",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
        },
    )
    d_lbls: CtDlbls | None = field(
        default=None,
        metadata={
            "name": "dLbls",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
        },
    )
    trendline: list[CtTrendline] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
        },
    )
    err_bars: list[CtErrBars] = field(
        default_factory=list,
        metadata={
            "name": "errBars",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
            "max_occurs": 2,
        },
    )
    x_val: CtAxDataSource | None = field(
        default=None,
        metadata={
            "name": "xVal",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
        },
    )
    y_val: CtNumDataSource | None = field(
        default=None,
        metadata={
            "name": "yVal",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
        },
    )
    bubble_size: CtNumDataSource | None = field(
        default=None,
        metadata={
            "name": "bubbleSize",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
        },
    )
    bubble3_d: CtBoolean2 | None = field(
        default=None,
        metadata={
            "name": "bubble3D",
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
