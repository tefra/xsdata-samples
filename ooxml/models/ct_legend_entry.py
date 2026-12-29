from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_boolean_2 import CtBoolean2
from ooxml.models.ct_extension_list_1 import CtExtensionList1
from ooxml.models.ct_text_body import CtTextBody
from ooxml.models.ct_unsigned_int import CtUnsignedInt

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/chart"


@dataclass(kw_only=True)
class CtLegendEntry:
    class Meta:
        name = "CT_LegendEntry"

    idx: CtUnsignedInt = field(
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
        }
    )
    delete_or_tx_pr: CtBoolean2 | CtTextBody | None = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "delete",
                    "type": CtBoolean2,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
                },
                {
                    "name": "txPr",
                    "type": CtTextBody,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
                },
            ),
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
