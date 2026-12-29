from __future__ import annotations

from dataclasses import dataclass, field
from decimal import Decimal

from xsdata.models.datatype import XmlDuration

from .customer_service_version_structure import CustomerServiceVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class LeftLuggageServiceVersionStructure(CustomerServiceVersionStructure):
    """
    Type for a LEFT LUGGAGE SERVICE.

    Attributes:
        counter_service: Whether left luggage is a counter service.
        self_service_lockers: Whether there are self service lockers.
        fee_per_bag: Whether there is a fee per bag.
        locker_fee: Whether there is a locker fee.
        maximum_bag_width: Width of Locker.
        maximum_bag_height: Height of Locker.
        maximum_bag_depth: Depth of Locker.
        maximum_bag_weight: Maximum weight of the luggage. +v1.1
        maximum_duration: Maximum time for which luggage can be left.
            +V1.1
    """

    class Meta:
        name = "LeftLuggageService_VersionStructure"

    counter_service: bool | None = field(
        default=None,
        metadata={
            "name": "CounterService",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    self_service_lockers: bool | None = field(
        default=None,
        metadata={
            "name": "SelfServiceLockers",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    fee_per_bag: bool | None = field(
        default=None,
        metadata={
            "name": "FeePerBag",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    locker_fee: bool | None = field(
        default=None,
        metadata={
            "name": "LockerFee",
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
    maximum_duration: XmlDuration | None = field(
        default=None,
        metadata={
            "name": "MaximumDuration",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
