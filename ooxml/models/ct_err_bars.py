from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_boolean_2 import CtBoolean2
from ooxml.models.ct_double import CtDouble
from ooxml.models.ct_err_bar_type import CtErrBarType
from ooxml.models.ct_err_dir import CtErrDir
from ooxml.models.ct_err_val_type import CtErrValType
from ooxml.models.ct_extension_list_1 import CtExtensionList1
from ooxml.models.ct_num_data_source import CtNumDataSource
from ooxml.models.ct_shape_properties import CtShapeProperties

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/chart"


@dataclass(kw_only=True)
class CtErrBars:
    class Meta:
        name = "CT_ErrBars"

    err_dir: CtErrDir | None = field(
        default=None,
        metadata={
            "name": "errDir",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
        },
    )
    err_bar_type: CtErrBarType = field(
        metadata={
            "name": "errBarType",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
        }
    )
    err_val_type: CtErrValType = field(
        metadata={
            "name": "errValType",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
        }
    )
    no_end_cap: CtBoolean2 | None = field(
        default=None,
        metadata={
            "name": "noEndCap",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
        },
    )
    plus: CtNumDataSource | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
        },
    )
    minus: CtNumDataSource | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
        },
    )
    val: CtDouble | None = field(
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
    ext_lst: CtExtensionList1 | None = field(
        default=None,
        metadata={
            "name": "extLst",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
        },
    )
