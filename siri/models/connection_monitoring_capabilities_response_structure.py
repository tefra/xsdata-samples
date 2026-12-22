from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.abstract_service_capabilities_response_structure import (
    AbstractServiceCapabilitiesResponseStructure,
)
from siri.models.connection_monitoring_permissions import (
    ConnectionMonitoringPermissions,
)
from siri.models.connection_monitoring_service_capabilities import (
    ConnectionMonitoringServiceCapabilities,
)
from siri.models.extensions_1 import Extensions1

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class ConnectionMonitoringCapabilitiesResponseStructure(
    AbstractServiceCapabilitiesResponseStructure
):
    """
    Type for Delivery for Connection Monitoring Capability.

    :ivar connection_monitoring_service_capabilities:
    :ivar connection_monitoring_permissions:
    :ivar extensions:
    :ivar version: Version number of response. Fixed
    """

    connection_monitoring_service_capabilities: (
        ConnectionMonitoringServiceCapabilities | None
    ) = field(
        default=None,
        metadata={
            "name": "ConnectionMonitoringServiceCapabilities",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    connection_monitoring_permissions: (
        ConnectionMonitoringPermissions | None
    ) = field(
        default=None,
        metadata={
            "name": "ConnectionMonitoringPermissions",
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
