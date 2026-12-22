from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.abstract_functional_service_request_structure import (
    AbstractFunctionalServiceRequestStructure,
)
from siri.models.stop_monitoring_filter_structure import (
    StopMonitoringFilterStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class StopMonitoringMultipleRequestStructure(
    AbstractFunctionalServiceRequestStructure
):
    """
    Type for Functional Service Request for Stop Monitoring Service on
    multiple stops.

    :ivar stop_monitoring_filter: Request particulars for an individual
        stop as part of a list of multiple= requests.
    :ivar version:
    """

    stop_monitoring_filter: list[StopMonitoringFilterStructure] = field(
        default_factory=list,
        metadata={
            "name": "StopMonitoringFIlter",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "min_occurs": 1,
        },
    )
    version: str = field(
        default="2.3",
        metadata={
            "type": "Attribute",
        },
    )
