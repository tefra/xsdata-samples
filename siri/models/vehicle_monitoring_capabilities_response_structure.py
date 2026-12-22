from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.abstract_service_capabilities_response_structure import (
    AbstractServiceCapabilitiesResponseStructure,
)
from siri.models.extensions_1 import Extensions1
from siri.models.vehicle_monitoring_permissions import (
    VehicleMonitoringPermissions,
)
from siri.models.vehicle_monitoring_service_capabilities import (
    VehicleMonitoringServiceCapabilities,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class VehicleMonitoringCapabilitiesResponseStructure(
    AbstractServiceCapabilitiesResponseStructure
):
    """
    Type for Delivery for Vehicle Monitoring Service.

    :ivar vehicle_monitoring_service_capabilities:
    :ivar vehicle_monitoring_permissions:
    :ivar extensions:
    :ivar version: Version number of response. Fixed
    """

    vehicle_monitoring_service_capabilities: (
        VehicleMonitoringServiceCapabilities | None
    ) = field(
        default=None,
        metadata={
            "name": "VehicleMonitoringServiceCapabilities",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    vehicle_monitoring_permissions: VehicleMonitoringPermissions | None = (
        field(
            default=None,
            metadata={
                "name": "VehicleMonitoringPermissions",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
            },
        )
    )
    extensions: Extensions1 | None = field(
        default=None,
        metadata={
            "name": "Extensions",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    version: str = field(
        default="2.3",
        metadata={
            "type": "Attribute",
        },
    )
