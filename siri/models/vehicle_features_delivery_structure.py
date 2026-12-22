from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.abstract_discovery_delivery_structure import (
    AbstractDiscoveryDeliveryStructure,
)
from siri.models.extensions_1 import Extensions1
from siri.models.vehicle_feature import VehicleFeature

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class VehicleFeaturesDeliveryStructure(AbstractDiscoveryDeliveryStructure):
    """
    Type for Response with Vehicle Features available to make requests.

    :ivar vehicle_feature:
    :ivar extensions:
    :ivar version: Version number of response. Fixed.
    """

    vehicle_feature: list[VehicleFeature] = field(
        default_factory=list,
        metadata={
            "name": "VehicleFeature",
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
