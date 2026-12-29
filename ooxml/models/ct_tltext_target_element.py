from __future__ import annotations

from dataclasses import dataclass, field
from typing import ForwardRef

from ooxml.models.ct_index_range import CtIndexRange

__NAMESPACE__ = "http://schemas.openxmlformats.org/presentationml/2006/main"


@dataclass(kw_only=True)
class CtTltextTargetElement:
    class Meta:
        name = "CT_TLTextTargetElement"

    char_rg_or_p_rg: (
        CtTltextTargetElement.CharRg | CtTltextTargetElement.PRg | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "charRg",
                    "type": ForwardRef("CtTltextTargetElement.CharRg"),
                    "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
                },
                {
                    "name": "pRg",
                    "type": ForwardRef("CtTltextTargetElement.PRg"),
                    "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
                },
            ),
        },
    )

    @dataclass(kw_only=True)
    class CharRg(CtIndexRange):
        pass

    @dataclass(kw_only=True)
    class PRg(CtIndexRange):
        pass
