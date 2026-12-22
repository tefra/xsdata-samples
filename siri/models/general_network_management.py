from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.extension_type import ExtensionType
from siri.models.general_network_management_type_enum import (
    GeneralNetworkManagementTypeEnum,
)
from siri.models.network_management import NetworkManagement
from siri.models.person_category_enum import PersonCategoryEnum

__NAMESPACE__ = "http://datex2.eu/schema/2_0RC1/2_0"


@dataclass(kw_only=True)
class GeneralNetworkManagement(NetworkManagement):
    general_network_management_type: GeneralNetworkManagementTypeEnum = field(
        metadata={
            "name": "generalNetworkManagementType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
        }
    )
    traffic_manually_directed_by: PersonCategoryEnum | None = field(
        default=None,
        metadata={
            "name": "trafficManuallyDirectedBy",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
        },
    )
    general_network_management_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "generalNetworkManagementExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
        },
    )
