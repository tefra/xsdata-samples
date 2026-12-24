from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.general_network_management_type_enum_2 import (
    GeneralNetworkManagementTypeEnum2,
)
from datexii.models.network_management import NetworkManagement
from datexii.models.person_category_enum_2 import PersonCategoryEnum2

__NAMESPACE__ = "http://datex2.eu/schema/3/situation"


@dataclass(kw_only=True)
class GeneralNetworkManagement(NetworkManagement):
    general_network_management_type: GeneralNetworkManagementTypeEnum2 = field(
        metadata={
            "name": "generalNetworkManagementType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        }
    )
    traffic_manually_directed_by: PersonCategoryEnum2 | None = field(
        default=None,
        metadata={
            "name": "trafficManuallyDirectedBy",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
    general_network_management_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_generalNetworkManagementExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
