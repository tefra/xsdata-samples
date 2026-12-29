from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .access_spaces_rel_structure import AccessSpacesRelStructure
from .accesses_rel_structure import AccessesRelStructure
from .air_submode import AirSubmode
from .all_public_transport_modes_enumeration import (
    AllPublicTransportModesEnumeration,
)
from .bus_submode import BusSubmode
from .coach_submode import CoachSubmode
from .explicit_equipments_rel_structure import ExplicitEquipmentsRelStructure
from .flexible_mode_of_operation_ref import FlexibleModeOfOperationRef
from .funicular_submode import FunicularSubmode
from .interchange_weighting_enumeration import InterchangeWeightingEnumeration
from .limited_use_type_enumeration import LimitedUseTypeEnumeration
from .metro_submode import MetroSubmode
from .navigation_paths_rel_structure import NavigationPathsRelStructure
from .personal_mode_of_operation_ref import PersonalModeOfOperationRef
from .public_code_structure import PublicCodeStructure
from .quays_rel_structure import QuaysRelStructure
from .rail_submode import RailSubmode
from .scheduled_mode_of_operation_ref import ScheduledModeOfOperationRef
from .site_path_junctions_rel_structure import SitePathJunctionsRelStructure
from .site_path_links_rel_structure import SitePathLinksRelStructure
from .site_version_structure import SiteVersionStructure
from .snow_and_ice_submode import SnowAndIceSubmode
from .stop_place_weight_enumeration import StopPlaceWeightEnumeration
from .stop_type_enumeration import StopTypeEnumeration
from .tariff_zone_refs_rel_structure import TariffZoneRefsRelStructure
from .telecabin_submode import TelecabinSubmode
from .topographic_place_refs_rel_structure import (
    TopographicPlaceRefsRelStructure,
)
from .tram_submode import TramSubmode
from .vehicle_pooling_ref import VehiclePoolingRef
from .vehicle_rental_ref import VehicleRentalRef
from .vehicle_sharing_ref import VehicleSharingRef
from .vehicle_stopping_places_rel_structure import (
    VehicleStoppingPlacesRelStructure,
)
from .water_submode import WaterSubmode

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class StopPlaceVersionStructure(SiteVersionStructure):
    """
    Type for a Version of a STOP PLACE.

    Attributes:
        public_code: Short public code for passengers to use when
            uniquely identifying the stop by SMS and other self-service
            channels.
        transport_mode: Primary PT MODE associated by this component.
        choice_1:
        mode_of_operation_ref_or_alternative_mode_of_operation_ref_or_conventional_mode_of_operation_ref:
        other_transport_modes: PUBLIC TRANSPORT MODES which may be
            accessed through associated place.
        tariff_zones: TARIFF ZONEs into which component falls.
        stop_place_type: Type of STOP PLACE.
        border_crossing: Whether STOP PLACE is a border crossing, that
            is a point, at which an international boundary between two
            countries may be crossed.
        unlocalised_equipments: Items of EQUIPMENT associated with STOP
            PLACE but not assigned to a point within it. More Localized
            EQUIPMENT should be included in an EQUIPMENT place.
        served_places: TOPOGRAPHICAL PLACEs that the STOP PLACE serves.
        main_terminus_for_places: TOPOGRAPHICAL PLACEs for which the
            STOP PLACE is a main terminus. Only certain stations will be
            deemed the main STOP PLACEs points. For example London has
            many rail stations but only some are main line termini.
            Geographic containment is not necessarily implied For
            example London Gatwick and, London Stansted airports are not
            in London, but are designated airports for London. Norwich
            station is not in Norwich, etc.
        limited_use: Further categorisation of stop as having
            topographic limitations.
        weighting: Default rating of the STOP PLACE for making
            interchanges.
        stop_place_weight: Type of expected INTERCHANGE at a STOP PLACE
            for use in journey planners and also for possible legal
            classification. +v1.1
        quays: QUAYs within the STOP PLACE.
        access_spaces: ACCESS SPACEs within the STOP PLACE.
        path_links: PATH LINKs for SITE.
        path_junctions: PATH JUNCTIONs within the SITE and or between
            the SITE elsewhere.
        accesses: ACCESS links for SITE.
        navigation_paths: NAVIGATION PATHs within the SITE and or
            between the SITE elsewhere.
        vehicle_stopping_places: VEHICLE STOPPING PLACEs within STOP
            PLACE.
    """

    class Meta:
        name = "StopPlace_VersionStructure"

    public_code: PublicCodeStructure | None = field(
        default=None,
        metadata={
            "name": "PublicCode",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    transport_mode: AllPublicTransportModesEnumeration | None = field(
        default=None,
        metadata={
            "name": "TransportMode",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    choice_1: (
        AirSubmode
        | BusSubmode
        | CoachSubmode
        | FunicularSubmode
        | MetroSubmode
        | TramSubmode
        | TelecabinSubmode
        | RailSubmode
        | WaterSubmode
        | SnowAndIceSubmode
        | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "AirSubmode",
                    "type": AirSubmode,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "BusSubmode",
                    "type": BusSubmode,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "CoachSubmode",
                    "type": CoachSubmode,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "FunicularSubmode",
                    "type": FunicularSubmode,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "MetroSubmode",
                    "type": MetroSubmode,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "TramSubmode",
                    "type": TramSubmode,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "TelecabinSubmode",
                    "type": TelecabinSubmode,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "RailSubmode",
                    "type": RailSubmode,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "WaterSubmode",
                    "type": WaterSubmode,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "SnowAndIceSubmode",
                    "type": SnowAndIceSubmode,
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
        },
    )
    mode_of_operation_ref_or_alternative_mode_of_operation_ref_or_conventional_mode_of_operation_ref: (
        PersonalModeOfOperationRef
        | VehiclePoolingRef
        | VehicleSharingRef
        | VehicleRentalRef
        | FlexibleModeOfOperationRef
        | ScheduledModeOfOperationRef
        | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "PersonalModeOfOperationRef",
                    "type": PersonalModeOfOperationRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "VehiclePoolingRef",
                    "type": VehiclePoolingRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "VehicleSharingRef",
                    "type": VehicleSharingRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "VehicleRentalRef",
                    "type": VehicleRentalRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "FlexibleModeOfOperationRef",
                    "type": FlexibleModeOfOperationRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "ScheduledModeOfOperationRef",
                    "type": ScheduledModeOfOperationRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
        },
    )
    other_transport_modes: Sequence[AllPublicTransportModesEnumeration] = (
        field(
            default_factory=list,
            metadata={
                "name": "OtherTransportModes",
                "type": "Element",
                "namespace": "http://www.netex.org.uk/netex",
                "tokens": True,
            },
        )
    )
    tariff_zones: TariffZoneRefsRelStructure | None = field(
        default=None,
        metadata={
            "name": "tariffZones",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    stop_place_type: StopTypeEnumeration | None = field(
        default=None,
        metadata={
            "name": "StopPlaceType",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    border_crossing: bool | None = field(
        default=None,
        metadata={
            "name": "BorderCrossing",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "false",
        },
    )
    unlocalised_equipments: ExplicitEquipmentsRelStructure | None = field(
        default=None,
        metadata={
            "name": "unlocalisedEquipments",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    served_places: TopographicPlaceRefsRelStructure | None = field(
        default=None,
        metadata={
            "name": "servedPlaces",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    main_terminus_for_places: TopographicPlaceRefsRelStructure | None = field(
        default=None,
        metadata={
            "name": "mainTerminusForPlaces",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    limited_use: LimitedUseTypeEnumeration | None = field(
        default=None,
        metadata={
            "name": "LimitedUse",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    weighting: InterchangeWeightingEnumeration | None = field(
        default=None,
        metadata={
            "name": "Weighting",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    stop_place_weight: StopPlaceWeightEnumeration | None = field(
        default=None,
        metadata={
            "name": "StopPlaceWeight",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    quays: QuaysRelStructure | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    access_spaces: AccessSpacesRelStructure | None = field(
        default=None,
        metadata={
            "name": "accessSpaces",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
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
    vehicle_stopping_places: VehicleStoppingPlacesRelStructure | None = field(
        default=None,
        metadata={
            "name": "vehicleStoppingPlaces",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
