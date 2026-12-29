from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_office_art_extension_list import CtOfficeArtExtensionList
from ooxml.models.st_cxn_type import StCxnType

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/diagram"


@dataclass(kw_only=True)
class CtCxn:
    class Meta:
        name = "CT_Cxn"

    ext_lst: CtOfficeArtExtensionList | None = field(
        default=None,
        metadata={
            "name": "extLst",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/diagram",
        },
    )
    model_id: int | str = field(
        metadata={
            "name": "modelId",
            "type": "Attribute",
        }
    )
    type_value: StCxnType = field(
        default=StCxnType.PAR_OF,
        metadata={
            "name": "type",
            "type": "Attribute",
        },
    )
    src_id: int | str = field(
        metadata={
            "name": "srcId",
            "type": "Attribute",
        }
    )
    dest_id: int | str = field(
        metadata={
            "name": "destId",
            "type": "Attribute",
        }
    )
    src_ord: int = field(
        metadata={
            "name": "srcOrd",
            "type": "Attribute",
        }
    )
    dest_ord: int = field(
        metadata={
            "name": "destOrd",
            "type": "Attribute",
        }
    )
    par_trans_id: int | str = field(
        default=0,
        metadata={
            "name": "parTransId",
            "type": "Attribute",
        },
    )
    sib_trans_id: int | str = field(
        default=0,
        metadata={
            "name": "sibTransId",
            "type": "Attribute",
        },
    )
    pres_id: str = field(
        default="",
        metadata={
            "name": "presId",
            "type": "Attribute",
        },
    )
