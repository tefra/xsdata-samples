from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_div_bdr import CtDivBdr
from ooxml.models.ct_on_off_2 import CtOnOff2
from ooxml.models.ct_signed_twips_measure import CtSignedTwipsMeasure

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtDiv:
    class Meta:
        name = "CT_Div"

    block_quote: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "blockQuote",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    body_div: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "bodyDiv",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    mar_left: CtSignedTwipsMeasure = field(
        metadata={
            "name": "marLeft",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        }
    )
    mar_right: CtSignedTwipsMeasure = field(
        metadata={
            "name": "marRight",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        }
    )
    mar_top: CtSignedTwipsMeasure = field(
        metadata={
            "name": "marTop",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        }
    )
    mar_bottom: CtSignedTwipsMeasure = field(
        metadata={
            "name": "marBottom",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        }
    )
    div_bdr: CtDivBdr | None = field(
        default=None,
        metadata={
            "name": "divBdr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    divs_child: list[CtDivs] = field(
        default_factory=list,
        metadata={
            "name": "divsChild",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    id: int = field(
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        }
    )


@dataclass(kw_only=True)
class CtDivs:
    class Meta:
        name = "CT_Divs"

    div: list[CtDiv] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
            "min_occurs": 1,
        },
    )
