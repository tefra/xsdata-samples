from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .data_object_request import DataObjectRequest
from .service_request_structure import ServiceRequestStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class ServiceRequest(ServiceRequestStructure):
    """
    Request from Consumer to Producer for immediate delivery of data.

    Answered with a ServiceDelivery (or a DataReadyRequest).
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"

    data_object_request: Sequence[DataObjectRequest] = field(
        default_factory=list,
        metadata={
            "name": "DataObjectRequest",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "min_occurs": 1,
        },
    )
