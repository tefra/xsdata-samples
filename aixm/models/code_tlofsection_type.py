from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.code_tlofsection_base_type_value import (
    CodeTlofsectionBaseTypeValue,
)
from aixm.models.nil_reason_enumeration_value import NilReasonEnumerationValue

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class CodeTlofsectionType:
    class Meta:
        name = "CodeTLOFSectionType"

    value: str | CodeTlofsectionBaseTypeValue | None = field(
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
