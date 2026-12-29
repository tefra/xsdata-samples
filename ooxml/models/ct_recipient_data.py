from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_base64_binary import CtBase64Binary
from ooxml.models.ct_decimal_number import CtDecimalNumber
from ooxml.models.ct_on_off_2 import CtOnOff2

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtRecipientData:
    class Meta:
        name = "CT_RecipientData"

    active: CtOnOff2 | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    column: CtDecimalNumber = field(
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        }
    )
    unique_tag: CtBase64Binary = field(
        metadata={
            "name": "uniqueTag",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        }
    )
