from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field
from decimal import Decimal

from .accesses_rel_structure import AccessesRelStructure
from .multilingual_string import MultilingualString
from .navigation_paths_rel_structure import NavigationPathsRelStructure
from .parking_areas_rel_structure import ParkingAreasRelStructure
from .parking_entrances_for_vehicles_rel_structure import (
    ParkingEntrancesForVehiclesRelStructure,
)
from .parking_layout_enumeration import ParkingLayoutEnumeration
from .parking_payment_process_enumeration import (
    ParkingPaymentProcessEnumeration,
)
from .parking_properties_rel_structure import ParkingPropertiesRelStructure
from .parking_reservation_enumeration import ParkingReservationEnumeration
from .parking_type_enumeration import ParkingTypeEnumeration
from .parking_vehicle_enumeration import ParkingVehicleEnumeration
from .payment_by_mobile_structure import PaymentByMobileStructure
from .payment_method_enumeration import PaymentMethodEnumeration
from .public_code_structure import PublicCodeStructure
from .site_path_junctions_rel_structure import SitePathJunctionsRelStructure
from .site_path_links_rel_structure import SitePathLinksRelStructure
from .site_version_structure import SiteVersionStructure
from .transport_type_refs_rel_structure import TransportTypeRefsRelStructure
from .type_of_parking_ref import TypeOfParkingRef
from .type_of_payment_method_refs_rel_structure import (
    TypeOfPaymentMethodRefsRelStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ParkingVersionStructure(SiteVersionStructure):
    """
    Type for a PARKING.

    Attributes:
        path_links: PATH LINKs for SITE.
        path_junctions: PATH JUNCTIONs within the SITE and or between
            the SITE elsewhere.
        accesses: ACCESS links for SITE.
        navigation_paths: NAVIGATION PATHs within the SITE and or
            between the SITE elsewhere.
        public_code: Short public code for passengers to use when
            uniquely identifying the stop by SMS and other self-service
            channels.
        label: Additional Label of PARKING.
        parking_type: Type of PARKING.
        type_of_parking_ref: Reference to a TYPE OF PARKING. +v1.2.2
        parking_vehicle_types: Types of Vehicle allowed in PARKING.
        vehicle_types: TRANSPORT TYPEs that may use PARKING - open
            codes. +v1.2.2
        parking_layout: Format of building.
        number_of_parking_levels: Total number of levels.
        principal_capacity: Number of parking places normally available
            excluding special spaces, reserved spaces etc.
        total_capacity: Total number of parking places including
            disabled spaces etc.
        overnight_parking_permitted: Whether Overnight Parking is
            permitted.
        prohibited_for_hazardous_materials: Whether parking of vehicles
            containing hazardous materials is prohibited. Default is
            true.
        recharging_available: Whether car park has recharging points.
        maximum_power_available: Maximum power available at Parking
            bays. +v2.0
        secure: Whether Parking is offered as secure.
        real_time_occupancy_available: Whether Real-time occupancy data
            is normally available.
        parking_payment_process: Payment Process for use of PARKING.
        payment_methods: Method of Payment for use of PARKING.
        types_of_payment_method: Method of Payment - open values. =V1.1
        default_currency: Default Currency for payment.
        currencies_accepted: Currencies accepted.
        cards_accepted: Cards accepted.
        parking_reservation: Reservation facilities for PARKING.
        booking_url: URL to make booking.
        payment_by_mobile: How to make payment by phone.
        free_parking_out_of_hours: Whether there is free parking out of
            hours.
        parking_properties: Properties of PARKING.
        parking_areas: PARKING AREAs within PARKING.
        vehicle_entrances: VEHICLE ENTRANCEs within PARKING.
    """

    class Meta:
        name = "Parking_VersionStructure"

    path_links: SitePathLinksRelStructure | None = field(
        default=None,
        metadata={
            "name": "pathLinks",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    path_junctions: SitePathJunctionsRelStructure | None = field(
        default=None,
        metadata={
            "name": "pathJunctions",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    accesses: AccessesRelStructure | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    navigation_paths: NavigationPathsRelStructure | None = field(
        default=None,
        metadata={
            "name": "navigationPaths",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    public_code: PublicCodeStructure | None = field(
        default=None,
        metadata={
            "name": "PublicCode",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    label: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "Label",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    parking_type: ParkingTypeEnumeration | None = field(
        default=None,
        metadata={
            "name": "ParkingType",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    type_of_parking_ref: TypeOfParkingRef | None = field(
        default=None,
        metadata={
            "name": "TypeOfParkingRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    parking_vehicle_types: Sequence[ParkingVehicleEnumeration] = field(
        default_factory=list,
        metadata={
            "name": "ParkingVehicleTypes",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "tokens": True,
        },
    )
    vehicle_types: TransportTypeRefsRelStructure | None = field(
        default=None,
        metadata={
            "name": "vehicleTypes",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    parking_layout: ParkingLayoutEnumeration | None = field(
        default=None,
        metadata={
            "name": "ParkingLayout",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    number_of_parking_levels: int | None = field(
        default=None,
        metadata={
            "name": "NumberOfParkingLevels",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    principal_capacity: int | None = field(
        default=None,
        metadata={
            "name": "PrincipalCapacity",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    total_capacity: int | None = field(
        default=None,
        metadata={
            "name": "TotalCapacity",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    overnight_parking_permitted: bool | None = field(
        default=None,
        metadata={
            "name": "OvernightParkingPermitted",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    prohibited_for_hazardous_materials: bool | None = field(
        default=None,
        metadata={
            "name": "ProhibitedForHazardousMaterials",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "true",
        },
    )
    recharging_available: bool | None = field(
        default=None,
        metadata={
            "name": "RechargingAvailable",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    maximum_power_available: Decimal | None = field(
        default=None,
        metadata={
            "name": "MaximumPowerAvailable",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    secure: bool | None = field(
        default=None,
        metadata={
            "name": "Secure",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    real_time_occupancy_available: bool | None = field(
        default=None,
        metadata={
            "name": "RealTimeOccupancyAvailable",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    parking_payment_process: Sequence[ParkingPaymentProcessEnumeration] = (
        field(
            default_factory=list,
            metadata={
                "name": "ParkingPaymentProcess",
                "type": "Element",
                "namespace": "http://www.netex.org.uk/netex",
                "tokens": True,
            },
        )
    )
    payment_methods: Sequence[PaymentMethodEnumeration] = field(
        default_factory=list,
        metadata={
            "name": "PaymentMethods",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "tokens": True,
        },
    )
    types_of_payment_method: TypeOfPaymentMethodRefsRelStructure | None = (
        field(
            default=None,
            metadata={
                "name": "typesOfPaymentMethod",
                "type": "Element",
                "namespace": "http://www.netex.org.uk/netex",
            },
        )
    )
    default_currency: str | None = field(
        default=None,
        metadata={
            "name": "DefaultCurrency",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "min_length": 3,
            "max_length": 3,
            "pattern": r"^(?:[A-Z][A-Z][A-Z])$",
        },
    )
    currencies_accepted: Sequence[str] = field(
        default_factory=list,
        metadata={
            "name": "CurrenciesAccepted",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "min_length": 3,
            "max_length": 3,
            "pattern": r"^(?:[A-Z][A-Z][A-Z])$",
            "tokens": True,
        },
    )
    cards_accepted: Sequence[str] = field(
        default_factory=list,
        metadata={
            "name": "CardsAccepted",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "tokens": True,
        },
    )
    parking_reservation: ParkingReservationEnumeration | None = field(
        default=None,
        metadata={
            "name": "ParkingReservation",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    booking_url: str | None = field(
        default=None,
        metadata={
            "name": "BookingUrl",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    payment_by_mobile: PaymentByMobileStructure | None = field(
        default=None,
        metadata={
            "name": "PaymentByMobile",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    free_parking_out_of_hours: bool | None = field(
        default=None,
        metadata={
            "name": "FreeParkingOutOfHours",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "true",
        },
    )
    parking_properties: ParkingPropertiesRelStructure | None = field(
        default=None,
        metadata={
            "name": "parkingProperties",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    parking_areas: ParkingAreasRelStructure | None = field(
        default=None,
        metadata={
            "name": "parkingAreas",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    vehicle_entrances: ParkingEntrancesForVehiclesRelStructure | None = field(
        default=None,
        metadata={
            "name": "vehicleEntrances",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
