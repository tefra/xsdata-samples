from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_extension_list_2 import CtExtensionList2
from ooxml.models.ct_text_list_style import CtTextListStyle

__NAMESPACE__ = "http://schemas.openxmlformats.org/presentationml/2006/main"


@dataclass(kw_only=True)
class CtSlideMasterTextStyles:
    class Meta:
        name = "CT_SlideMasterTextStyles"

    title_style: CtTextListStyle | None = field(
        default=None,
        metadata={
            "name": "titleStyle",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        },
    )
    body_style: CtTextListStyle | None = field(
        default=None,
        metadata={
            "name": "bodyStyle",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        },
    )
    other_style: CtTextListStyle | None = field(
        default=None,
        metadata={
            "name": "otherStyle",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        },
    )
    ext_lst: CtExtensionList2 | None = field(
        default=None,
        metadata={
            "name": "extLst",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        },
    )
