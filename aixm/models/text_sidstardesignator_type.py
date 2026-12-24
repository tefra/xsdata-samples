from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.nil_reason_enumeration_value import NilReasonEnumerationValue

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class TextSidstardesignatorType:
    class Meta:
        name = "TextSIDSTARDesignatorType"

    value: str | None = field(
        metadata={
            "min_length": 1,
            "max_length": 7,
            "pattern": r"([A-Z]|[0-9])+([ \+\-/]*([A-Z]|[0-9])+)*",
            "nillable": True,
        }
    )
    nil_reason: str | NilReasonEnumerationValue | None = field(
        default=None,
        metadata={
            "name": "nilReason",
            "type": "Attribute",
            "pattern": r"other:\w{2,}",
        },
    )
