from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.general_network_management_type_enum_2 import (
    GeneralNetworkManagementTypeEnum2,
)
from datexii.models.network_management_definition import (
    NetworkManagementDefinition,
)
from datexii.models.person_category_enum_2 import PersonCategoryEnum2

__NAMESPACE__ = "http://datex2.eu/schema/3/trafficManagementPlan"


@dataclass(kw_only=True)
class GeneralNetworkManagementDefinition(NetworkManagementDefinition):
    general_network_management_type: GeneralNetworkManagementTypeEnum2 = field(
        metadata={
            "name": "generalNetworkManagementType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficManagementPlan",
        }
    )
    traffic_manually_directed_by: PersonCategoryEnum2 | None = field(
        default=None,
        metadata={
            "name": "trafficManuallyDirectedBy",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficManagementPlan",
        },
    )
    general_network_management_definition_extension: ExtensionType | None = (
        field(
            default=None,
            metadata={
                "name": "_generalNetworkManagementDefinitionExtension",
                "type": "Element",
                "namespace": "http://datex2.eu/schema/3/trafficManagementPlan",
            },
        )
    )
