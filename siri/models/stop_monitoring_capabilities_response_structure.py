from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.abstract_service_capabilities_response_structure import (
    AbstractServiceCapabilitiesResponseStructure,
)
from siri.models.extensions_1 import Extensions1
from siri.models.stop_monitoring_permissions import StopMonitoringPermissions
from siri.models.stop_monitoring_service_capabilities import (
    StopMonitoringServiceCapabilities,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class StopMonitoringCapabilitiesResponseStructure(
    AbstractServiceCapabilitiesResponseStructure
):
    """
    Type for Delivery for Stop Monitoring Service.

    :ivar stop_monitoring_service_capabilities:
    :ivar stop_monitoring_permissions:
    :ivar extensions:
    :ivar version: Version number of response. Fixed
    """

    stop_monitoring_service_capabilities: (
        StopMonitoringServiceCapabilities | None
    ) = field(
        default=None,
        metadata={
            "name": "StopMonitoringServiceCapabilities",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    stop_monitoring_permissions: StopMonitoringPermissions | None = field(
        default=None,
        metadata={
            "name": "StopMonitoringPermissions",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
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
