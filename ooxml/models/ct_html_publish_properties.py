from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_custom_show_id import CtCustomShowId
from ooxml.models.ct_empty_2 import CtEmpty2
from ooxml.models.ct_extension_list_2 import CtExtensionList2
from ooxml.models.ct_index_range import CtIndexRange

__NAMESPACE__ = "http://schemas.openxmlformats.org/presentationml/2006/main"


@dataclass(kw_only=True)
class CtHtmlPublishProperties:
    class Meta:
        name = "CT_HtmlPublishProperties"

    sld_all_or_sld_rg_or_cust_show: (
        CtEmpty2 | CtIndexRange | CtCustomShowId
    ) = field(
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "sldAll",
                    "type": CtEmpty2,
                    "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
                },
                {
                    "name": "sldRg",
                    "type": CtIndexRange,
                    "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
                },
                {
                    "name": "custShow",
                    "type": CtCustomShowId,
                    "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
                },
            ),
        }
    )
    ext_lst: CtExtensionList2 | None = field(
        default=None,
        metadata={
            "name": "extLst",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        },
    )
    show_speaker_notes: bool = field(
        default=True,
        metadata={
            "name": "showSpeakerNotes",
            "type": "Attribute",
        },
    )
    target: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    title: str = field(
        default="",
        metadata={
            "type": "Attribute",
        },
    )
    id: str = field(
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/relationships",
        }
    )
