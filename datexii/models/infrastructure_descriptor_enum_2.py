from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.infrastructure_descriptor_enum_1 import (
    InfrastructureDescriptorEnum1,
)
from datexii.models.infrastructure_descriptor_enum_extension_type import (
    InfrastructureDescriptorEnumExtensionType,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/locationReferencing"


@dataclass(kw_only=True)
class InfrastructureDescriptorEnum2:
    class Meta:
        name = "_InfrastructureDescriptorEnum"

    value: InfrastructureDescriptorEnum1 = field()
    extended_value: InfrastructureDescriptorEnumExtensionType | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
