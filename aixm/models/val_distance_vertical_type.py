from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.nil_reason_enumeration_value import NilReasonEnumerationValue
from aixm.models.uom_distance_vertical_type_value import (
    UomDistanceVerticalTypeValue,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class ValDistanceVerticalType:
    value: str | None = field(
        metadata={
            "pattern": r"^(?:((\+|\-){0,1}[0-9]{1,8}(\.[0-9]{1,4}){0,1})|UNL|GND|FLOOR|CEILING)$",
            "nillable": True,
        }
    )
    uom: str | UomDistanceVerticalTypeValue | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "pattern": r"^(?:OTHER(:([^\x00-#%-*,-/:;?@\[-\]_{}\x7f-\xa1\xab\xad\xb7\xbb\xbf\u2000-\u2043\u2045-\u2051\u2053-\u206f\u3000-\u3003\u3008-\u3011\u3014-\u301f]|_){1,58})?)$",
        },
    )
    nil_reason: str | NilReasonEnumerationValue | None = field(
        default=None,
        metadata={
            "name": "nilReason",
            "type": "Attribute",
            "pattern": r"^(?:other:[^\x00-#%-*,-/:;?@\[-\]_{}\x7f-\xa1\xab\xad\xb7\xbb\xbf\u2000-\u2043\u2045-\u2051\u2053-\u206f\u3000-\u3003\u3008-\u3011\u3014-\u301f]{2,})$",
        },
    )
