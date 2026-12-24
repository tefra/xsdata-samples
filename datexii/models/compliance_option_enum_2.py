from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.compliance_option_enum_1 import ComplianceOptionEnum1
from datexii.models.compliance_option_enum_extension_type import (
    ComplianceOptionEnumExtensionType,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/situation"


@dataclass(kw_only=True)
class ComplianceOptionEnum2:
    class Meta:
        name = "_ComplianceOptionEnum"

    value: ComplianceOptionEnum1 = field()
    extended_value: ComplianceOptionEnumExtensionType | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
