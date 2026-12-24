from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.comment_type_enum_1 import CommentTypeEnum1
from datexii.models.comment_type_enum_extension_type import (
    CommentTypeEnumExtensionType,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/situation"


@dataclass(kw_only=True)
class CommentTypeEnum2:
    class Meta:
        name = "_CommentTypeEnum"

    value: CommentTypeEnum1 = field()
    extended_value: CommentTypeEnumExtensionType | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
