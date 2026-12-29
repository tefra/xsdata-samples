from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_extension_list_2 import CtExtensionList2
from ooxml.models.st_ole_object_follow_color_scheme import (
    StOleObjectFollowColorScheme,
)

__NAMESPACE__ = "http://schemas.openxmlformats.org/presentationml/2006/main"


@dataclass(kw_only=True)
class CtOleObjectEmbed:
    class Meta:
        name = "CT_OleObjectEmbed"

    ext_lst: CtExtensionList2 | None = field(
        default=None,
        metadata={
            "name": "extLst",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        },
    )
    follow_color_scheme: StOleObjectFollowColorScheme = field(
        default=StOleObjectFollowColorScheme.NONE,
        metadata={
            "name": "followColorScheme",
            "type": "Attribute",
        },
    )
