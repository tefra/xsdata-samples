from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.general_network_management_type_enum_1 import (
    GeneralNetworkManagementTypeEnum1,
)
from datexii.models.general_network_management_type_enum_extension_type import (
    GeneralNetworkManagementTypeEnumExtensionType,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/situation"


@dataclass(kw_only=True)
class GeneralNetworkManagementTypeEnum2:
    class Meta:
        name = "_GeneralNetworkManagementTypeEnum"

    value: GeneralNetworkManagementTypeEnum1 = field()
    extended_value: GeneralNetworkManagementTypeEnumExtensionType | None = (
        field(
            default=None,
            metadata={
                "name": "_extendedValue",
                "type": "Attribute",
            },
        )
    )
