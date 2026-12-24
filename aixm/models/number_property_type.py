from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.decimal import DecimalType
from aixm.models.integer import Integer
from aixm.models.nil_reason_enumeration_value import NilReasonEnumerationValue
from aixm.models.real import Real

__NAMESPACE__ = "http://www.isotc211.org/2005/gco"


@dataclass(kw_only=True)
class NumberPropertyType:
    class Meta:
        name = "Number_PropertyType"

    real_or_decimal_or_integer: Real | DecimalType | Integer | None = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "Real",
                    "type": Real,
                    "namespace": "http://www.isotc211.org/2005/gco",
                },
                {
                    "name": "Decimal",
                    "type": DecimalType,
                    "namespace": "http://www.isotc211.org/2005/gco",
                },
                {
                    "name": "Integer",
                    "type": Integer,
                    "namespace": "http://www.isotc211.org/2005/gco",
                },
            ),
        },
    )
    nil_reason: str | NilReasonEnumerationValue | None = field(
        default=None,
        metadata={
            "name": "nilReason",
            "type": "Attribute",
            "namespace": "http://www.isotc211.org/2005/gco",
            "pattern": r"other:\w{2,}",
        },
    )
