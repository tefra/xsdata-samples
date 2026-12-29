from __future__ import annotations

from dataclasses import dataclass, field

from .car_pooling_service_version_structure import (
    CarPoolingServiceVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class CarPoolingService(CarPoolingServiceVersionStructure):
    """
    A transport service that connects users (driver and passenger(s)) for
    carrying out trips. +v1.2.2.

    Attributes:
        id: Identifier of GENERAL POOLING SERVICE.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
