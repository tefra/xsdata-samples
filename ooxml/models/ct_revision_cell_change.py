from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_cell import CtCell
from ooxml.models.ct_dxf import CtDxf
from ooxml.models.ct_extension_list_3 import CtExtensionList3

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtRevisionCellChange:
    class Meta:
        name = "CT_RevisionCellChange"

    oc: CtCell | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    nc: CtCell = field(
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        }
    )
    odxf: CtDxf | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    ndxf: CtDxf | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    ext_lst: CtExtensionList3 | None = field(
        default=None,
        metadata={
            "name": "extLst",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    r_id: int = field(
        metadata={
            "name": "rId",
            "type": "Attribute",
        }
    )
    ua: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
    ra: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
    s_id: int = field(
        metadata={
            "name": "sId",
            "type": "Attribute",
        }
    )
    odxf_attribute: bool = field(
        default=False,
        metadata={
            "name": "odxf",
            "type": "Attribute",
        },
    )
    xf_dxf: bool = field(
        default=False,
        metadata={
            "name": "xfDxf",
            "type": "Attribute",
        },
    )
    s: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
    dxf: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
    num_fmt_id: int | None = field(
        default=None,
        metadata={
            "name": "numFmtId",
            "type": "Attribute",
        },
    )
    quote_prefix: bool = field(
        default=False,
        metadata={
            "name": "quotePrefix",
            "type": "Attribute",
        },
    )
    old_quote_prefix: bool = field(
        default=False,
        metadata={
            "name": "oldQuotePrefix",
            "type": "Attribute",
        },
    )
    ph: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
    old_ph: bool = field(
        default=False,
        metadata={
            "name": "oldPh",
            "type": "Attribute",
        },
    )
    end_of_list_formula_update: bool = field(
        default=False,
        metadata={
            "name": "endOfListFormulaUpdate",
            "type": "Attribute",
        },
    )
