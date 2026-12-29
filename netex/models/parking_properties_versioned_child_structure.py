from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDuration

from .bay_geometry_enumeration import BayGeometryEnumeration
from .entity_in_version_structure import VersionedChildStructure
from .multilingual_string import MultilingualString
from .parking_area_refs_rel_structure import ParkingAreaRefsRelStructure
from .parking_capacities_rel_structure import ParkingCapacitiesRelStructure
from .parking_ref import ParkingRef
from .parking_stay_enumeration import ParkingStayEnumeration
from .parking_user_enumeration import ParkingUserEnumeration
from .parking_vehicle_enumeration import ParkingVehicleEnumeration
from .parking_visibility_enumeration import ParkingVisibilityEnumeration
from .recharging_station_ref import RechargingStationRef
from .transport_type_refs_rel_structure import TransportTypeRefsRelStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ParkingPropertiesVersionedChildStructure(VersionedChildStructure):
    """
    Type for a PARKING PROPERTies.

    Attributes:
        name: Name of PARKING PROPERTIes.+V1.2.2
        parking_ref:
        parking_user_types: Type of users: disabled, all etc.
        parking_vehicle_types: Type of vehicle that PARKING allows.
        vehicle_types: TRANSPORT TYPEs that may use PARKING - open
            codes. +v1.2.2
        parking_stay_list: Nature of stay in PARKING.
        maximum_stay: Maximum allowed Stay as Duration.
        secure_parking: Whether Parking is secured by surveillance and
            other measures.surveillance.
        bay_geometry: Relative positioning of Parking bays. +v1.2.2
        parking_visibility: Visible Indication of parking area. +v1.2.2
        monitored_bays: Whether real-time availability data is normally
            available for any of the individual BAYs of the PARKING or
            PARKING AREA.
        areas: PARKING AREA to which properties apply +v1.1.
        spaces: Available spaces within PARKING AREA.
    """

    class Meta:
        name = "ParkingProperties_VersionedChildStructure"

    name: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "Name",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    parking_ref: RechargingStationRef | ParkingRef | None = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "RechargingStationRef",
                    "type": RechargingStationRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "ParkingRef",
                    "type": ParkingRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
        },
    )
    parking_user_types: Sequence[ParkingUserEnumeration] = field(
        default_factory=list,
        metadata={
            "name": "ParkingUserTypes",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "tokens": True,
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
    parking_stay_list: Sequence[ParkingStayEnumeration] = field(
        default_factory=list,
        metadata={
            "name": "ParkingStayList",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "tokens": True,
        },
    )
    maximum_stay: XmlDuration | None = field(
        default=None,
        metadata={
            "name": "MaximumStay",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    secure_parking: bool | None = field(
        default=None,
        metadata={
            "name": "SecureParking",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    bay_geometry: BayGeometryEnumeration | None = field(
        default=None,
        metadata={
            "name": "BayGeometry",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    parking_visibility: ParkingVisibilityEnumeration | None = field(
        default=None,
        metadata={
            "name": "ParkingVisibility",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    monitored_bays: bool | None = field(
        default=None,
        metadata={
            "name": "MonitoredBays",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    areas: ParkingAreaRefsRelStructure | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    spaces: ParkingCapacitiesRelStructure | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
