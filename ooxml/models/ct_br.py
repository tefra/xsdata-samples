from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_br_clear import StBrClear
from ooxml.models.st_br_type import StBrType

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtBr:
    class Meta:
        name = "CT_Br"

    type_value: StBrType | None = field(
        default=None,
        metadata={
            "name": "type",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    clear: StBrClear | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
