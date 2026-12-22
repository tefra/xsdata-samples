from __future__ import annotations

from dataclasses import dataclass

from siri.models.service_request_structure import ServiceRequestStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class ServiceRequest(ServiceRequestStructure):
    """
    Request from Consumer to Producer for immediate delivery of data.

    Answered with a ServiceDelivery (or a DataReadyRequest).
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"
