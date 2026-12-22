from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.abstract_service_capabilities_response_structure import (
    AbstractServiceCapabilitiesResponseStructure,
)
from siri.models.extensions_1 import Extensions1
from siri.models.facility_monitoring_permissions import (
    FacilityMonitoringPermissions,
)
from siri.models.facility_monitoring_service_capabilities import (
    FacilityMonitoringServiceCapabilities,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class FacilityMonitoringCapabilitiesResponseStructure(
    AbstractServiceCapabilitiesResponseStructure
):
    """
    Type for Delivery for Vehicle Monitoring Service.

    :ivar facility_monitoring_service_capabilities:
    :ivar facility_monitoring_permissions:
    :ivar extensions:
    :ivar version: Version number of response. Fixed
    """

    facility_monitoring_service_capabilities: (
        FacilityMonitoringServiceCapabilities | None
    ) = field(
        default=None,
        metadata={
            "name": "FacilityMonitoringServiceCapabilities",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    facility_monitoring_permissions: FacilityMonitoringPermissions | None = (
        field(
            default=None,
            metadata={
                "name": "FacilityMonitoringPermissions",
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
