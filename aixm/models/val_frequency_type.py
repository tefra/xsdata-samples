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
            "pattern": r"OTHER(:(\w|_){1,58})?",
        },
    )
    nil_reason: str | NilReasonEnumerationValue | None = field(
        default=None,
        metadata={
            "name": "nilReason",
            "type": "Attribute",
            "pattern": r"other:\w{2,}",
        },
    )
