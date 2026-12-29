from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_num_data import CtNumData
from ooxml.models.ct_num_ref import CtNumRef

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/chart"


@dataclass(kw_only=True)
class CtNumDataSource:
    class Meta:
        name = "CT_NumDataSource"

    num_ref_or_num_lit: CtNumRef | CtNumData = field(
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "numRef",
                    "type": CtNumRef,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
                },
                {
                    "name": "numLit",
                    "type": CtNumData,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
                },
            ),
        }
    )
