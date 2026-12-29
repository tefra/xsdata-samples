from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_built_in_unit import CtBuiltInUnit
from ooxml.models.ct_disp_units_lbl import CtDispUnitsLbl
from ooxml.models.ct_double import CtDouble
from ooxml.models.ct_extension_list_1 import CtExtensionList1

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/chart"


@dataclass(kw_only=True)
class CtDispUnits:
    class Meta:
        name = "CT_DispUnits"

    cust_unit_or_built_in_unit: CtDouble | CtBuiltInUnit = field(
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "custUnit",
                    "type": CtDouble,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
                },
                {
                    "name": "builtInUnit",
                    "type": CtBuiltInUnit,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
                },
            ),
        }
    )
    disp_units_lbl: CtDispUnitsLbl | None = field(
        default=None,
        metadata={
            "name": "dispUnitsLbl",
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
