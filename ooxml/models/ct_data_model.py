from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_background_formatting import CtBackgroundFormatting
from ooxml.models.ct_cxn_list import CtCxnList
from ooxml.models.ct_office_art_extension_list import CtOfficeArtExtensionList
from ooxml.models.ct_pt_list import CtPtList
from ooxml.models.ct_whole_e2o_formatting import CtWholeE2OFormatting

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/diagram"


@dataclass(kw_only=True)
class CtDataModel:
    class Meta:
        name = "CT_DataModel"

    pt_lst: CtPtList = field(
        metadata={
            "name": "ptLst",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/diagram",
        }
    )
    cxn_lst: CtCxnList | None = field(
        default=None,
        metadata={
            "name": "cxnLst",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/diagram",
        },
    )
    bg: CtBackgroundFormatting | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/diagram",
        },
    )
    whole: CtWholeE2OFormatting | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/diagram",
        },
    )
    ext_lst: CtOfficeArtExtensionList | None = field(
        default=None,
        metadata={
            "name": "extLst",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/diagram",
        },
    )
