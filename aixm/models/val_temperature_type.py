from __future__ import annotations

from dataclasses import dataclass, field
from decimal import Decimal

from aixm.models.nil_reason_enumeration_value import NilReasonEnumerationValue
from aixm.models.uom_temperature_type_value import UomTemperatureTypeValue

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class ValTemperatureType:
    value: Decimal | None = field(
        metadata={
            "nillable": True,
        }
    )
    uom: str | UomTemperatureTypeValue | None = field(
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
