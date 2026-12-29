from __future__ import annotations

from dataclasses import dataclass, field
from decimal import Decimal

from .accepted_driver_permits_rel_structure import (
    AcceptedDriverPermitsRelStructure,
)
from .licence_requirements_enumeration import LicenceRequirementsEnumeration
from .simple_vehicle_category_enumeration import (
    SimpleVehicleCategoryEnumeration,
)
from .transport_type_version_structure import TransportTypeVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class SimpleVehicleTypeVersionStructure(TransportTypeVersionStructure):
    """
    Type for a PERSONAL TRANSPORT TYPE.

    Attributes:
        length: The length of a VEHICLE of the type.
        width: The width of a VEHICLE of the type. +v1.1
        height: The height of a VEHICLE of the type. +v1.1
        weight: The weight of a VEHICLE of the type. +v1.1
        first_axle_height: The height of the first axle of a VEHICLE of
            the type.
        licence_requirements: Licence requirements to use.
        vehicle_category: Category of vehicle.
        number_of_wheels: Number of wheels of the vehicle. +v2.0
        minimum_age: Minimum age to use TRANSPORT TYPE.
        portable: Whether vehicle can be carried easily, e.g. scooter,
            skateboard, foldable bicycle.
        accepted_driver_permits: Required permit to operate the vehicle.
            +v2.0
    """

    class Meta:
        name = "SimpleVehicleType_VersionStructure"

    length: Decimal | None = field(
        default=None,
        metadata={
            "name": "Length",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    width: Decimal | None = field(
        default=None,
        metadata={
            "name": "Width",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    height: Decimal | None = field(
        default=None,
        metadata={
            "name": "Height",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    weight: Decimal | None = field(
        default=None,
        metadata={
            "name": "Weight",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    first_axle_height: Decimal | None = field(
        default=None,
        metadata={
            "name": "FirstAxleHeight",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    licence_requirements: LicenceRequirementsEnumeration | None = field(
        default=None,
        metadata={
            "name": "LicenceRequirements",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    vehicle_category: SimpleVehicleCategoryEnumeration | None = field(
        default=None,
        metadata={
            "name": "VehicleCategory",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    number_of_wheels: int | None = field(
        default=None,
        metadata={
            "name": "NumberOfWheels",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    minimum_age: int | None = field(
        default=None,
        metadata={
            "name": "MinimumAge",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    portable: bool | None = field(
        default=None,
        metadata={
            "name": "Portable",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    accepted_driver_permits: AcceptedDriverPermitsRelStructure | None = field(
        default=None,
        metadata={
            "name": "acceptedDriverPermits",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
