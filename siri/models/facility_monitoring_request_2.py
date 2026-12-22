from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.extensions_structure import ExtensionsStructure
from siri.models.facility_monitoring_request_structure import (
    FacilityMonitoringRequestStructure,
)
from siri.models.ws_service_request_info_structure import (
    WsServiceRequestInfoStructure,
)

__NAMESPACE__ = "http://wsdl.siri.org.uk"


@dataclass(kw_only=True)
class FacilityMonitoringRequest2:
    class Meta:
        name = "FacilityMonitoringRequest"
        namespace = "http://wsdl.siri.org.uk"

    service_request_info: WsServiceRequestInfoStructure = field(
        metadata={
            "name": "ServiceRequestInfo",
            "type": "Element",
            "namespace": "",
        }
    )
    request: FacilityMonitoringRequestStructure = field(
        metadata={
            "name": "Request",
            "type": "Element",
            "namespace": "",
        }
    )
    request_extension: ExtensionsStructure = field(
        metadata={
            "name": "RequestExtension",
            "type": "Element",
            "namespace": "",
        }
    )
