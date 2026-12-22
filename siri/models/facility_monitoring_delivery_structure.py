from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.abstract_service_delivery_structure import (
    AbstractServiceDeliveryStructure,
)
from siri.models.extensions_1 import Extensions1
from siri.models.facility_condition import FacilityCondition

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class FacilityMonitoringDeliveryStructure(AbstractServiceDeliveryStructure):
    """
    Type for Delivery for Vehicle Monitoring Service.

    Provides information about one or more vehicles; each has its own
    VEHICLE activity element.

    :ivar facility_condition:
    :ivar extensions:
    :ivar version: Version number of response. Fixed
    """

    facility_condition: list[FacilityCondition] = field(
        default_factory=list,
        metadata={
            "name": "FacilityCondition",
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
