from __future__ import annotations

from dataclasses import dataclass, field
from decimal import Decimal

from .car_pooling_service_ref import CarPoolingServiceRef
from .chauffeured_vehicle_service_ref import ChauffeuredVehicleServiceRef
from .online_service_ref import OnlineServiceRef
from .taxi_service_ref import TaxiServiceRef
from .transport_zone_use_enumeration import TransportZoneUseEnumeration
from .vehicle_rental_service_ref import VehicleRentalServiceRef
from .vehicle_sharing_service_ref import VehicleSharingServiceRef
from .vehicle_type_zone_restrictions_rel_structure import (
    VehicleTypeZoneRestrictionsRelStructure,
)
from .zone_rule_applicability_enumeration import (
    ZoneRuleApplicabilityEnumeration,
)
from .zone_version_structure import ZoneVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class MobilityServiceConstraintZoneVersionStructure(ZoneVersionStructure):
    """
    Type for MOBILITY SERVICE CONSTRAINT ZONE restricts id.

    Attributes:
        rule_applicability: Applicability of rule inside (default) or
            outside of zone.
        zone_use: How ZONE may be used.
        maximum_speed: Maximum speed in ZONE.
        mobility_service_ref_or_common_vehicle_service_ref_or_vehicle_pooling_service_ref:
        vehicle_restrictions: Vehicle restrictions in Zone
    """

    class Meta:
        name = "MobilityServiceConstraintZone_VersionStructure"

    rule_applicability: ZoneRuleApplicabilityEnumeration | None = field(
        default=None,
        metadata={
            "name": "RuleApplicability",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "inside",
        },
    )
    zone_use: TransportZoneUseEnumeration | None = field(
        default=None,
        metadata={
            "name": "ZoneUse",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    maximum_speed: Decimal | None = field(
        default=None,
        metadata={
            "name": "MaximumSpeed",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    mobility_service_ref_or_common_vehicle_service_ref_or_vehicle_pooling_service_ref: (
        OnlineServiceRef
        | VehicleRentalServiceRef
        | VehicleSharingServiceRef
        | ChauffeuredVehicleServiceRef
        | TaxiServiceRef
        | CarPoolingServiceRef
        | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "OnlineServiceRef",
                    "type": OnlineServiceRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "VehicleRentalServiceRef",
                    "type": VehicleRentalServiceRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "VehicleSharingServiceRef",
                    "type": VehicleSharingServiceRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "ChauffeuredVehicleServiceRef",
                    "type": ChauffeuredVehicleServiceRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "TaxiServiceRef",
                    "type": TaxiServiceRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "CarPoolingServiceRef",
                    "type": CarPoolingServiceRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
        },
    )
    vehicle_restrictions: VehicleTypeZoneRestrictionsRelStructure | None = (
        field(
            default=None,
            metadata={
                "name": "vehicleRestrictions",
                "type": "Element",
                "namespace": "http://www.netex.org.uk/netex",
            },
        )
    )
