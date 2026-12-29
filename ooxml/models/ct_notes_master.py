from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_color_mapping import CtColorMapping
from ooxml.models.ct_common_slide_data import CtCommonSlideData
from ooxml.models.ct_extension_list_modify import CtExtensionListModify
from ooxml.models.ct_header_footer_2 import CtHeaderFooter2
from ooxml.models.ct_text_list_style import CtTextListStyle

__NAMESPACE__ = "http://schemas.openxmlformats.org/presentationml/2006/main"


@dataclass(kw_only=True)
class CtNotesMaster:
    class Meta:
        name = "CT_NotesMaster"

    c_sld: CtCommonSlideData = field(
        metadata={
            "name": "cSld",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        }
    )
    clr_map: CtColorMapping = field(
        metadata={
            "name": "clrMap",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        }
    )
    hf: CtHeaderFooter2 | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        },
    )
    notes_style: CtTextListStyle | None = field(
        default=None,
        metadata={
            "name": "notesStyle",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        },
    )
    ext_lst: CtExtensionListModify | None = field(
        default=None,
        metadata={
            "name": "extLst",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        },
    )
