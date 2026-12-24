from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.code_ndbusage_base_type_value import CodeNdbusageBaseTypeValue
from aixm.models.nil_reason_enumeration_value import NilReasonEnumerationValue

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class CodeNdbusageType:
    class Meta:
        name = "CodeNDBUsageType"

    value: str | CodeNdbusageBaseTypeValue | None = field(
        metadata={
            "pattern": r"OTHER(:(\w|_){1,58})?",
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
