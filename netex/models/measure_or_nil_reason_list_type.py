from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .nil_reason_enumeration_value import NilReasonEnumerationValue

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class MeasureOrNilReasonListType:
    """
    gml:MeasureOrNilReasonListType provides for a list of quantities.

    An instance element may also include embedded values from
    NilReasonType. It is intended to be used in situations where a value is
    expected, but the value may be absent for some reason.
    """

    value: Sequence[str | NilReasonEnumerationValue] = field(
        default_factory=list,
        metadata={
            "tokens": True,
        },
    )
    uom: str = field(
        metadata={
            "type": "Attribute",
            "pattern": r"^(?:[^: \n\r\t]+|([a-zA-Z][a-zA-Z0-9\-\+\.]*:|\.\./|\./|#).*)$",
        }
    )
