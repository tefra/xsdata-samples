from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field
from decimal import Decimal

from .local_service_version_structure import LocalServiceVersionStructure
from .luggage_service_facility_enumeration import (
    LuggageServiceFacilityEnumeration,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class LuggageServiceVersionStructure(LocalServiceVersionStructure):
    """
    Type for LUGGAGE SERVICE.

    Attributes:
        luggage_service_facility_list: LUGGAGE SERVICEs available.
        luggage_trolleys: Whether there are trolleys.
        wheelchair_luggage_trolleys: Whether there are wheel chair
            trolleys.
        free_to_use: Whether the service is free to use.
        maximum_bag_width: Maximum width of luggage accepted by service.
        maximum_bag_height: Maximum height of luggage accepted by
            service.
        maximum_bag_depth: Maximum depth of luggage accepted by service.
        maximum_bag_weight: Maximum weight of the luggage. +v1.1
        luggage_maximal_weigth: Maximum weight of the luggage (in
            kilograms).
    """

    class Meta:
        name = "LuggageService_VersionStructure"

    luggage_service_facility_list: Sequence[
        LuggageServiceFacilityEnumeration
    ] = field(
        default_factory=list,
        metadata={
            "name": "LuggageServiceFacilityList",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "tokens": True,
        },
    )
    luggage_trolleys: bool | None = field(
        default=None,
        metadata={
            "name": "LuggageTrolleys",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    wheelchair_luggage_trolleys: bool | None = field(
        default=None,
        metadata={
            "name": "WheelchairLuggageTrolleys",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    free_to_use: bool | None = field(
        default=None,
        metadata={
            "name": "FreeToUse",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    maximum_bag_width: Decimal | None = field(
        default=None,
        metadata={
            "name": "MaximumBagWidth",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    maximum_bag_height: Decimal | None = field(
        default=None,
        metadata={
            "name": "MaximumBagHeight",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    maximum_bag_depth: Decimal | None = field(
        default=None,
        metadata={
            "name": "MaximumBagDepth",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    maximum_bag_weight: Decimal | None = field(
        default=None,
        metadata={
            "name": "MaximumBagWeight",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    luggage_maximal_weigth: Decimal | None = field(
        default=None,
        metadata={
            "name": "LuggageMaximalWeigth",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
