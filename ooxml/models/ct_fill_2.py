from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_ext import StExt
from ooxml.models.st_fill_type_1 import StFillType1

__NAMESPACE__ = "urn:schemas-microsoft-com:office:office"


@dataclass(kw_only=True)
class CtFill2:
    class Meta:
        name = "CT_Fill"

    ext: StExt | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "urn:schemas-microsoft-com:vml",
        },
    )
    type_value: StFillType1 | None = field(
        default=None,
        metadata={
            "name": "type",
            "type": "Attribute",
        },
    )
