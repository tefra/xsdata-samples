from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.network_management import NetworkManagement
from datexii.models.speed_management_type_enum_2 import (
    SpeedManagementTypeEnum2,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/situation"


@dataclass(kw_only=True)
class SpeedManagement(NetworkManagement):
    speed_management_type: SpeedManagementTypeEnum2 | None = field(
        default=None,
        metadata={
            "name": "speedManagementType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
    temporary_speed_limit: float | None = field(
        default=None,
        metadata={
            "name": "temporarySpeedLimit",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
    speed_management_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_speedManagementExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
