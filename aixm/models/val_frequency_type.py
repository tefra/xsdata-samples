from __future__ import annotations

from dataclasses import dataclass, field
from decimal import Decimal

from aixm.models.nil_reason_enumeration_value import NilReasonEnumerationValue
from aixm.models.uom_frequency_type_value import UomFrequencyTypeValue

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class ValFrequencyType:
    value: Decimal | None = field(
        metadata={
            "min_exclusive": Decimal(0),
            "nillable": True,
        }
    )
    uom: str | UomFrequencyTypeValue | None = field(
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
