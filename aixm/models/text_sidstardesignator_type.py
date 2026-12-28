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
            "pattern": r"^(?:([A-Z]|[0-9])+([ \+\-/]*([A-Z]|[0-9])+)*)$",
            "nillable": True,
        }
    )
    nil_reason: str | NilReasonEnumerationValue | None = field(
        default=None,
        metadata={
            "name": "nilReason",
            "type": "Attribute",
            "pattern": r"^(?:other:[^\x00-#%-*,-/:;?@\[-\]_{}\x7f-\xa1\xab\xad\xb7\xbb\xbf\u2000-\u2043\u2045-\u2051\u2053-\u206f\u3000-\u3003\u3008-\u3011\u3014-\u301f]{2,})$",
        },
    )
