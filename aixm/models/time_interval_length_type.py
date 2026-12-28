from __future__ import annotations

from dataclasses import dataclass, field
from decimal import Decimal

from aixm.models.time_unit_type_value import TimeUnitTypeValue

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class TimeIntervalLengthType:
    value: Decimal = field()
    unit: str | TimeUnitTypeValue = field(
        metadata={
            "type": "Attribute",
            "pattern": r"^(?:other:[^\x00-#%-*,-/:;?@\[-\]_{}\x7f-\xa1\xab\xad\xb7\xbb\xbf\u2000-\u2043\u2045-\u2051\u2053-\u206f\u3000-\u3003\u3008-\u3011\u3014-\u301f]{2,})$",
        }
    )
    radix: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    factor: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
