from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_extension_list_modify import CtExtensionListModify
from ooxml.models.st_direction_3 import StDirection3
from ooxml.models.st_placeholder_size import StPlaceholderSize
from ooxml.models.st_placeholder_type import StPlaceholderType

__NAMESPACE__ = "http://schemas.openxmlformats.org/presentationml/2006/main"


@dataclass(kw_only=True)
class CtPlaceholder2:
    class Meta:
        name = "CT_Placeholder"

    ext_lst: CtExtensionListModify | None = field(
        default=None,
        metadata={
            "name": "extLst",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        },
    )
    type_value: StPlaceholderType = field(
        default=StPlaceholderType.OBJ,
        metadata={
            "name": "type",
            "type": "Attribute",
        },
    )
    orient: StDirection3 = field(
        default=StDirection3.HORZ,
        metadata={
            "type": "Attribute",
        },
    )
    sz: StPlaceholderSize = field(
        default=StPlaceholderSize.FULL,
        metadata={
            "type": "Attribute",
        },
    )
    idx: int = field(
        default=0,
        metadata={
            "type": "Attribute",
        },
    )
    has_custom_prompt: bool = field(
        default=False,
        metadata={
            "name": "hasCustomPrompt",
            "type": "Attribute",
        },
    )
