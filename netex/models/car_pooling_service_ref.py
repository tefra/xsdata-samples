from __future__ import annotations

from dataclasses import dataclass

from .car_pooling_service_ref_structure import CarPoolingServiceRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class CarPoolingServiceRef(CarPoolingServiceRefStructure):
    """
    Identifier of an CAR POOLING SERVICE. +v1.2.2.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"
