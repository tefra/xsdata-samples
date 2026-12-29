from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_multi_lvl_str_ref import CtMultiLvlStrRef
from ooxml.models.ct_num_data import CtNumData
from ooxml.models.ct_num_ref import CtNumRef
from ooxml.models.ct_str_data import CtStrData
from ooxml.models.ct_str_ref import CtStrRef

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/chart"


@dataclass(kw_only=True)
class CtAxDataSource:
    class Meta:
        name = "CT_AxDataSource"

    choice: CtMultiLvlStrRef | CtNumRef | CtNumData | CtStrRef | CtStrData = (
        field(
            metadata={
                "type": "Elements",
                "choices": (
                    {
                        "name": "multiLvlStrRef",
                        "type": CtMultiLvlStrRef,
                        "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
                    },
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
                    {
                        "name": "strRef",
                        "type": CtStrRef,
                        "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
                    },
                    {
                        "name": "strLit",
                        "type": CtStrData,
                        "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
                    },
                ),
            }
        )
    )
