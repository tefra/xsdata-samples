from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_extension_list_2 import CtExtensionList2
from ooxml.models.st_print_color_mode import StPrintColorMode
from ooxml.models.st_print_what import StPrintWhat

__NAMESPACE__ = "http://schemas.openxmlformats.org/presentationml/2006/main"


@dataclass(kw_only=True)
class CtPrintProperties:
    class Meta:
        name = "CT_PrintProperties"

    ext_lst: CtExtensionList2 | None = field(
        default=None,
        metadata={
            "name": "extLst",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        },
    )
    prn_what: StPrintWhat = field(
        default=StPrintWhat.SLIDES,
        metadata={
            "name": "prnWhat",
            "type": "Attribute",
        },
    )
    clr_mode: StPrintColorMode = field(
        default=StPrintColorMode.CLR,
        metadata={
            "name": "clrMode",
            "type": "Attribute",
        },
    )
    hidden_slides: bool = field(
        default=False,
        metadata={
            "name": "hiddenSlides",
            "type": "Attribute",
        },
    )
    scale_to_fit_paper: bool = field(
        default=False,
        metadata={
            "name": "scaleToFitPaper",
            "type": "Attribute",
        },
    )
    frame_slides: bool = field(
        default=False,
        metadata={
            "name": "frameSlides",
            "type": "Attribute",
        },
    )
