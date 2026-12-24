from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.capacity_management import CapacityManagement
from datexii.models.network_management_extended_urban import (
    NetworkManagementExtendedUrban,
)
from datexii.models.rerouting_management_enhanced import (
    ReroutingManagementEnhanced,
)
from datexii.models.sign_setting import SignSetting

__NAMESPACE__ = "http://datex2.eu/schema/3/situation"


@dataclass(kw_only=True)
class NetworkManagementExtensionType:
    class Meta:
        name = "_NetworkManagementExtensionType"

    network_management_extended_urban: (
        NetworkManagementExtendedUrban | None
    ) = field(
        default=None,
        metadata={
            "name": "networkManagementExtendedUrban",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
    rerouting_management_enhanced: ReroutingManagementEnhanced | None = field(
        default=None,
        metadata={
            "name": "reroutingManagementEnhanced",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
    sign_setting: SignSetting | None = field(
        default=None,
        metadata={
            "name": "signSetting",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
    capacity_management: CapacityManagement | None = field(
        default=None,
        metadata={
            "name": "capacityManagement",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
    other_element: list[object] = field(
        default_factory=list,
        metadata={
            "type": "Wildcard",
            "namespace": "##other",
        },
    )
