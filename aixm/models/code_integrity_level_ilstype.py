from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.code_integrity_level_ilsbase_type_value import (
    CodeIntegrityLevelIlsbaseTypeValue,
)
from aixm.models.nil_reason_enumeration_value import NilReasonEnumerationValue

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class CodeIntegrityLevelIlstype:
    class Meta:
        name = "CodeIntegrityLevelILSType"

    value: str | CodeIntegrityLevelIlsbaseTypeValue | None = field(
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
