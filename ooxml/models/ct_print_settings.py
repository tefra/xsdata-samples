from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_header_footer_1 import CtHeaderFooter1
from ooxml.models.ct_page_margins_1 import CtPageMargins1
from ooxml.models.ct_page_setup_1 import CtPageSetup1
from ooxml.models.ct_rel_id import CtRelId

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/chart"


@dataclass(kw_only=True)
class CtPrintSettings:
    class Meta:
        name = "CT_PrintSettings"

    header_footer: CtHeaderFooter1 | None = field(
        default=None,
        metadata={
            "name": "headerFooter",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
        },
    )
    page_margins: CtPageMargins1 | None = field(
        default=None,
        metadata={
            "name": "pageMargins",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
        },
    )
    page_setup: CtPageSetup1 | None = field(
        default=None,
        metadata={
            "name": "pageSetup",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
        },
    )
    legacy_drawing_hf: CtRelId | None = field(
        default=None,
        metadata={
            "name": "legacyDrawingHF",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
        },
    )
