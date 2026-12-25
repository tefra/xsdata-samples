from netex.models.activation_point import ActivationPoint
from netex.models.activation_points_in_frame_rel_structure import ActivationPointsInFrameRelStructure
from netex.models.administrative_zones_rel_structure import AdministrativeZone
from netex.models.administrative_zones_rel_structure import AdministrativeZonesRelStructure
from netex.models.alternative_name import AlternativeName
from netex.models.alternative_names_rel_structure import AlternativeNamesRelStructure
from netex.models.authority import Authority
from netex.models.beacon_point import BeaconPoint
from netex.models.blacklist import Blacklist
from netex.models.blacklists_in_frame_rel_structure import BlacklistsInFrameRelStructure
from netex.models.booking_arrangement import BookingArrangement
from netex.models.booking_arrangements_in_frame_rel_structure import BookingArrangementsInFrameRelStructure
from netex.models.car_model_profile import CarModelProfile
from netex.models.codespace import Codespace
from netex.models.codespaces_rel_structure import CodespacesRelStructure
from netex.models.compound_train import CompoundTrain
from netex.models.control_centre import ControlCentre
from netex.models.cycle_model_profile import CycleModelProfile
from netex.models.data_objects_rel_structure import DataObjectsRelStructure
from netex.models.dated_service_journey import DatedServiceJourney
from netex.models.dead_run import DeadRun
from netex.models.department import Department
from netex.models.entity_in_version_structure import AlternativeText
from netex.models.entity_in_version_structure import AlternativeTextsRelStructure
from netex.models.entity_in_version_structure import AvailabilityCondition
from netex.models.entity_in_version_structure import OperatingDay
from netex.models.entity_in_version_structure import OperatingDaysRelStructure
from netex.models.entity_in_version_structure import TimebandVersionedChildStructure
from netex.models.entity_in_version_structure import TimebandsRelStructure
from netex.models.entity_in_version_structure import ValidBetween
from netex.models.entity_in_version_structure import ValidDuring
from netex.models.entity_in_version_structure import ValidityCondition
from netex.models.entity_in_version_structure import ValidityConditionsRelStructure
from netex.models.entity_in_version_structure import ValidityTrigger
from netex.models.equipment_place import EquipmentPlace
from netex.models.equipment_places_rel_structure import EquipmentPlacesRelStructure
from netex.models.equipments_rel_structure import EquipmentsRelStructure
from netex.models.extensions_2 import Extensions2
from netex.models.facility_requirement import FacilityRequirement
from netex.models.facility_requirements_rel_structure import FacilityRequirementsRelStructure
from netex.models.fare_zone import FareZone
from netex.models.flexible_line import FlexibleLine
from netex.models.flexible_stop_place import FlexibleStopPlace
from netex.models.flexible_stop_places_in_frame_rel_structure import FlexibleStopPlacesInFrameRelStructure
from netex.models.general_version_frame_structure import CompositeFrame
from netex.models.general_version_frame_structure import FramesRelStructure
from netex.models.general_zone import GeneralZone
from netex.models.group_of_entities_in_frame_rel_structure import GroupOfEntitiesInFrameRelStructure
from netex.models.group_of_lines import GroupOfLines
from netex.models.group_of_operators import GroupOfOperators
from netex.models.group_of_stop_places import GroupOfStopPlaces
from netex.models.groups_of_lines_in_frame_rel_structure import GroupsOfLinesInFrameRelStructure
from netex.models.groups_of_operators_in_frame_rel_structure import GroupsOfOperatorsInFrameRelStructure
from netex.models.groups_of_stop_places_in_frame_rel_structure import GroupsOfStopPlacesInFrameRelStructure
from netex.models.heading_sign import HeadingSign
from netex.models.infrastructure_elements_in_frame_rel_structure import InfrastructureElementsInFrameRelStructure
from netex.models.infrastructure_frame import InfrastructureFrame
from netex.models.infrastructure_junctions_in_frame_rel_structure import InfrastructureJunctionsInFrameRelStructure
from netex.models.journey_patterns_in_frame_rel_structure import JourneyPatternsInFrameRelStructure
from netex.models.journeys_in_frame_rel_structure import JourneysInFrameRelStructure
from netex.models.key_list import KeyList
from netex.models.key_value_structure import KeyValueStructure
from netex.models.line import Line
from netex.models.lines_in_frame_rel_structure import LinesInFrameRelStructure
from netex.models.management_agent import ManagementAgent
from netex.models.multilingual_string import MultilingualString
from netex.models.operating_day_view import OperatingDayView
from netex.models.operating_department import OperatingDepartment
from netex.models.operational_context import OperationalContext
from netex.models.operational_contexts_in_frame_rel_structure import OperationalContextsInFrameRelStructure
from netex.models.operator import Operator
from netex.models.operator_ref import OperatorRef
from netex.models.organisation_part import OrganisationPart
from netex.models.organisation_parts_rel_structure import OrganisationPartsRelStructure
from netex.models.organisations_in_frame_rel_structure import OrganisationsInFrameRelStructure
from netex.models.other_organisation import OtherOrganisation
from netex.models.parking import Parking
from netex.models.parking_area import ParkingArea
from netex.models.parking_areas_rel_structure import ParkingAreasRelStructure
from netex.models.parking_bay import ParkingBay
from netex.models.parking_bays_rel_structure import ParkingBaysRelStructure
from netex.models.parking_capacities_rel_structure import ParkingCapacitiesRelStructure
from netex.models.parking_capacity import ParkingCapacity
from netex.models.parking_entrance_for_vehicles import ParkingEntranceForVehicles
from netex.models.parking_entrances_for_vehicles_rel_structure import ParkingEntrancesForVehiclesRelStructure
from netex.models.parking_passenger_entrance import ParkingPassengerEntrance
from netex.models.parking_properties import ParkingProperties
from netex.models.parking_properties_rel_structure import ParkingPropertiesRelStructure
from netex.models.parkings_in_frame_rel_structure import ParkingsInFrameRelStructure
from netex.models.participant_ref import ParticipantRef
from netex.models.passenger_capacities_rel_structure import PassengerCapacitiesRelStructure
from netex.models.passenger_capacity import PassengerCapacity
from netex.models.place_lighting import PlaceLighting
from netex.models.point_of_interest import PointOfInterest
from netex.models.point_of_interest_classification import PointOfInterestClassification
from netex.models.point_of_interest_classifications_in_frame_rel_structure import PointOfInterestClassificationsInFrameRelStructure
from netex.models.point_projection import PointProjection
from netex.models.point_ref_structure import PointRefStructure
from netex.models.point_refs_rel_structure import PointRefsRelStructure
from netex.models.points_in_journey_pattern_rel_structure import PointsInJourneyPatternRelStructure
from netex.models.points_of_interest_in_frame_rel_structure import PointsOfInterestInFrameRelStructure
from netex.models.projections_rel_structure import ProjectionsRelStructure
from netex.models.publication_delivery import PublicationDelivery
from netex.models.quay import Quay
from netex.models.quays_rel_structure import QuaysRelStructure
from netex.models.railway_element import RailwayElement
from netex.models.railway_junction import RailwayJunction
from netex.models.railway_point_ref_structure import RailwayPointRefStructure
from netex.models.recharging_point_assignment import RechargingPointAssignment
from netex.models.recharging_point_assignments_rel_structure import RechargingPointAssignmentsRelStructure
from netex.models.resource_frame import ResourceFrame
from netex.models.responsibility_role_assignment import ResponsibilityRoleAssignment
from netex.models.responsibility_role_assignments_rel_structure import ResponsibilityRoleAssignmentsRelStructure
from netex.models.responsibility_set import ResponsibilitySet
from netex.models.responsibility_sets_rel_structure import ResponsibilitySetsRelStructure
from netex.models.road_element import RoadElement
from netex.models.road_junction import RoadJunction
from netex.models.road_point_ref_structure import RoadPointRefStructure
from netex.models.scheduled_stop_point import ScheduledStopPoint
from netex.models.scheduled_stop_point_ref import ScheduledStopPointRef
from netex.models.scheduled_stop_point_ref_structure import ScheduledStopPointRefStructure
from netex.models.scheduled_stop_points_in_frame_rel_structure import ScheduledStopPointsInFrameRelStructure
from netex.models.schematic_map import SchematicMap
from netex.models.schematic_map_member_versioned_child_structure import SchematicMapMemberVersionedChildStructure
from netex.models.schematic_map_members_rel_structure import SchematicMapMembersRelStructure
from netex.models.schematic_maps_in_frame_rel_structure import SchematicMapsInFrameRelStructure
from netex.models.sections_in_sequence_rel_structure import JourneyPattern
from netex.models.service_booking_arrangement import ServiceBookingArrangement
from netex.models.service_booking_arrangements_in_frame_rel_structure import ServiceBookingArrangementsInFrameRelStructure
from netex.models.service_facility_set import ServiceFacilitySet
from netex.models.service_facility_sets_in_frame_rel_structure import ServiceFacilitySetsInFrameRelStructure
from netex.models.service_facility_sets_rel_structure import ServiceFacilitySetsRelStructure
from netex.models.service_frame import ServiceFrame
from netex.models.service_journey import ServiceJourney
from netex.models.service_link import ServiceLink
from netex.models.service_links_in_frame_rel_structure import ServiceLinksInFrameRelStructure
from netex.models.service_pattern import ServicePattern
from netex.models.service_patterns_in_frame_rel_structure import ServicePatternsInFrameRelStructure
from netex.models.serviced_organisation import ServicedOrganisation
from netex.models.site_entrances_rel_structure import SiteEntrancesRelStructure
from netex.models.site_facility_set import SiteFacilitySet
from netex.models.site_facility_sets_in_frame_rel_structure import SiteFacilitySetsInFrameRelStructure
from netex.models.site_frame import SiteFrame
from netex.models.special_service import SpecialService
from netex.models.stop_area import StopArea
from netex.models.stop_areas_in_frame_rel_structure import StopAreasInFrameRelStructure
from netex.models.stop_place import StopPlace
from netex.models.stop_place_entrance import StopPlaceEntrance
from netex.models.stop_places_in_frame_rel_structure import StopPlacesInFrameRelStructure
from netex.models.stop_point_in_journey_pattern import StopPointInJourneyPattern
from netex.models.stop_points_in_journey_pattern_rel_structure import StopPointsInJourneyPatternRelStructure
from netex.models.tariff_zone import TariffZone
from netex.models.tariff_zones_in_frame_rel_structure import TariffZonesInFrameRelStructure
from netex.models.template_service_journey import TemplateServiceJourney
from netex.models.timetable_frame import TimetableFrame
from netex.models.timing_point_in_journey_pattern import TimingPointInJourneyPattern
from netex.models.topographic_place import TopographicPlace
from netex.models.topographic_place_descriptor_versioned_child_structure import TopographicPlaceDescriptorVersionedChildStructure
from netex.models.topographic_places_in_frame_rel_structure import TopographicPlacesInFrameRelStructure
from netex.models.train import Train
from netex.models.train_component import TrainComponent
from netex.models.train_components_rel_structure import TrainComponentsRelStructure
from netex.models.train_element import TrainElement
from netex.models.transport_organisation_refs_rel_structure import TransportOrganisationRefsRelStructure
from netex.models.travel_agent import TravelAgent
from netex.models.type_of_equipment import TypeOfEquipment
from netex.models.types_of_equipment_rel_structure import TypesOfEquipmentRelStructure
from netex.models.vehicle import Vehicle
from netex.models.vehicle_equipment_profile import VehicleEquipmentProfile
from netex.models.vehicle_equipment_profiles_in_frame_rel_structure import VehicleEquipmentProfilesInFrameRelStructure
from netex.models.vehicle_journey import VehicleJourney
from netex.models.vehicle_model import VehicleModel
from netex.models.vehicle_model_profiles_in_frame_rel_structure import VehicleModelProfilesInFrameRelStructure
from netex.models.vehicle_models_in_frame_rel_structure import VehicleModelsInFrameRelStructure
from netex.models.vehicle_types_in_frame_rel_structure import VehicleTypesInFrameRelStructure
from netex.models.vehicles_in_frame_rel_structure import VehiclesInFrameRelStructure
from netex.models.whitelist import Whitelist
from netex.models.whitelists_in_frame_rel_structure import WhitelistsInFrameRelStructure
from netex.models.wire_element import WireElement
from netex.models.wire_junction import WireJunction
from netex.models.wire_point_ref import WirePointRef
from netex.models.wire_point_ref_structure import WirePointRefStructure
from netex.models.zone import Zone
from netex.models.zone_projection import ZoneProjection
from netex.models.zone_ref_structure import ZoneRefStructure
from netex.models.zones_in_frame_rel_structure import ZonesInFrameRelStructure
from xsdata.models.datatype import XmlDate
from xsdata.models.datatype import XmlDateTime
from xsdata.models.datatype import XmlDuration
from xsdata.models.datatype import XmlTime


obj = PublicationDelivery(
    publication_timestamp=XmlDateTime(2010, 5, 17, 9, 30, 47, 0, 0),
    participant_ref=ParticipantRef(
        value='SYS001'
    ),
    publication_refresh_interval=XmlDuration("P7D"),
    description=MultilingualString(
        content=[
            'Netex basic Uniquness check ',
        ]
    ),
    data_objects=DataObjectsRelStructure(
        choice=[
            CompositeFrame(
                id='mybus:ntwkf001',
                version='001',
                codespaces=CodespacesRelStructure(
                    codespace_ref_or_codespace=[
                        Codespace(
                            id='bar',
                            xmlns='bar',
                            xmlns_url='Test'
                        ),
                    ]
                ),
                frames=FramesRelStructure(
                    common_frame=[
                        ResourceFrame(
                            id='bar:foo',
                            version='001',
                            organisations=OrganisationsInFrameRelStructure(
                                organisation_dummy_or_transport_organisation_dummy=[
                                    Operator(
                                        id='bar:foo',
                                        version='001'
                                    ),
                                    Authority(
                                        id='bar:foo2',
                                        version='001'
                                    ),
                                    ServicedOrganisation(
                                        id='bar:foo3',
                                        version='001'
                                    ),
                                    TravelAgent(
                                        id='bar:foo4',
                                        version='001'
                                    ),
                                    ManagementAgent(
                                        id='bar:foo5',
                                        version='001'
                                    ),
                                    OtherOrganisation(
                                        id='bar:foo5',
                                        validity_conditions_or_valid_between=[
                                            ValidityConditionsRelStructure(
                                                choice=[
                                                    ValidityCondition(
                                                        id='bar:foo',
                                                        version='001'
                                                    ),
                                                    ValidityTrigger(
                                                        id='bar:foo1',
                                                        version='001'
                                                    ),
                                                    AvailabilityCondition(
                                                        id='bar:foo3',
                                                        version='001',
                                                        timebands=TimebandsRelStructure(
                                                            timeband_ref_or_timeband=[
                                                                TimebandVersionedChildStructure(
                                                                    id='bar:foo',
                                                                    version='001',
                                                                    start_time_or_start_event=XmlTime(0, 0, 0, 0)
                                                                ),
                                                            ]
                                                        ),
                                                        operating_days=OperatingDaysRelStructure(
                                                            operating_day_ref_or_operating_day=[
                                                                OperatingDay(
                                                                    id='bar:foo',
                                                                    version='001',
                                                                    calendar_date=XmlDate(2001, 1, 1)
                                                                ),
                                                            ]
                                                        )
                                                    ),
                                                    ValidDuring(
                                                        id='bar:foo',
                                                        version='001'
                                                    ),
                                                    ValidBetween(
                                                        id='bar:foo2',
                                                        version='001'
                                                    ),
                                                ]
                                            ),
                                        ],
                                        alternative_texts=AlternativeTextsRelStructure(
                                            alternative_text=[
                                                AlternativeText(
                                                    id='bar:foo',
                                                    version='001',
                                                    text=MultilingualString(
                                                        content=[
                                                            'Fum',
                                                        ]
                                                    ),
                                                    attribute_name='Name-1'
                                                ),
                                            ]
                                        ),
                                        version='001',
                                        key_list=KeyList(
                                            key_value=[
                                                KeyValueStructure(
                                                    key='bar',
                                                    value='foo',
                                                    type_of_key='bar:foo'
                                                ),
                                            ]
                                        ),
                                        extensions=Extensions2(

                                        ),
                                        alternative_names=AlternativeNamesRelStructure(
                                            alternative_name=[
                                                AlternativeName(
                                                    id='bar:foo-1',
                                                    version='001',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Foo',
                                                        ]
                                                    )
                                                ),
                                            ]
                                        ),
                                        parts=OrganisationPartsRelStructure(
                                            organisation_part_ref_or_organisation_part_dummy=[
                                                OrganisationPart(
                                                    id='bar:foo',
                                                    version='001',
                                                    administrative_zones=AdministrativeZonesRelStructure(
                                                        administrative_zone_ref_or_transport_administrative_zone_or_administrative_zone=[
                                                            AdministrativeZone(
                                                                id='bar:foo',
                                                                version='001'
                                                            ),
                                                        ]
                                                    )
                                                ),
                                                ControlCentre(
                                                    id='bar:foo',
                                                    version='001'
                                                ),
                                                Department(
                                                    id='bar:foo',
                                                    version='001'
                                                ),
                                                OperatingDepartment(
                                                    id='bar:foo1',
                                                    version='001'
                                                ),
                                            ]
                                        ),
                                        own_responsibility_sets=ResponsibilitySetsRelStructure(
                                            responsibility_set_ref_or_responsibility_set=[
                                                ResponsibilitySet(
                                                    id='bar:foo',
                                                    version='001',
                                                    roles=ResponsibilityRoleAssignmentsRelStructure(
                                                        responsibility_role_assignment=[
                                                            ResponsibilityRoleAssignment(
                                                                id='bar:foo',
                                                                version='001'
                                                            ),
                                                        ]
                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                ]
                            ),
                            groups_of_operators=GroupsOfOperatorsInFrameRelStructure(
                                group_of_operators=[
                                    GroupOfOperators(
                                        id='bar:foo',
                                        version='001',
                                        members=TransportOrganisationRefsRelStructure(
                                            transport_organisation_ref=[
                                                OperatorRef(
                                                    value='',
                                                    version='001',
                                                    ref='bar:foo'
                                                ),
                                            ]
                                        )
                                    ),
                                ]
                            ),
                            operational_contexts=OperationalContextsInFrameRelStructure(
                                operational_context=[
                                    OperationalContext(
                                        id='bar:foo',
                                        version='001'
                                    ),
                                ]
                            ),
                            vehicle_types=VehicleTypesInFrameRelStructure(
                                transport_type_dummy_or_train_dummy=[
                                    Train(
                                        id='bar:foo',
                                        version='001',
                                        satisfies_facility_requirements=FacilityRequirementsRelStructure(
                                            facility_requirement_ref_or_facility_requirement=[
                                                FacilityRequirement(
                                                    id='bar:foo',
                                                    version='001'
                                                ),
                                            ]
                                        ),
                                        components=TrainComponentsRelStructure(
                                            train_component_ref_or_train_component=[
                                                TrainComponent(
                                                    id='bar:foo-1',
                                                    version='001',
                                                    choice=TrainElement(
                                                        id='bar:foo',
                                                        version='001',
                                                        capacities=PassengerCapacitiesRelStructure(
                                                            passenger_capacity_ref_or_passenger_capacity_or_passenger_vehicle_capacity=[
                                                                PassengerCapacity(
                                                                    id='bar:foo',
                                                                    version='001'
                                                                ),
                                                            ]
                                                        ),
                                                        facilities=ServiceFacilitySetsRelStructure(
                                                            restricted_service_facility_set_ref_or_service_facility_set_ref_or_service_facility_set=[
                                                                ServiceFacilitySet(
                                                                    id='bar:foo',
                                                                    version='001',
                                                                    other_facilities=TypesOfEquipmentRelStructure(
                                                                        type_of_equipment_ref_or_type_of_equipment=[
                                                                            TypeOfEquipment(
                                                                                id='bar:foo',
                                                                                version='001'
                                                                            ),
                                                                        ]
                                                                    )
                                                                ),
                                                            ]
                                                        )
                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                    CompoundTrain(
                                        id='bar:foo',
                                        version='001'
                                    ),
                                ]
                            ),
                            vehicle_models=VehicleModelsInFrameRelStructure(
                                vehicle_model=[
                                    VehicleModel(
                                        id='bar:foo',
                                        version='001'
                                    ),
                                ]
                            ),
                            vehicle_equipment_profiles=VehicleEquipmentProfilesInFrameRelStructure(
                                vehicle_equipment_profile_or_recharging_equipment_profile=[
                                    VehicleEquipmentProfile(
                                        id='bar:foo',
                                        version='001'
                                    ),
                                ]
                            ),
                            vehicle_model_profiles=VehicleModelProfilesInFrameRelStructure(
                                car_model_profile_or_cycle_model_profile=[
                                    CarModelProfile(
                                        id='bar:foo',
                                        version='001'
                                    ),
                                    CycleModelProfile(
                                        id='bar:foo',
                                        version='001'
                                    ),
                                ]
                            ),
                            vehicles=VehiclesInFrameRelStructure(
                                vehicle=[
                                    Vehicle(
                                        id='bar:foo10',
                                        version='001'
                                    ),
                                ]
                            ),
                            schematic_maps=SchematicMapsInFrameRelStructure(
                                schematic_map=[
                                    SchematicMap(
                                        id='bar:foo',
                                        version='001',
                                        members=SchematicMapMembersRelStructure(
                                            schematic_map_member=[
                                                SchematicMapMemberVersionedChildStructure(
                                                    id='bar:foo',
                                                    version='001'
                                                ),
                                            ]
                                        )
                                    ),
                                ]
                            ),
                            groups_of_entities=GroupOfEntitiesInFrameRelStructure(
                                choice=[
                                    Zone(
                                        id='bar:foo10',
                                        version='001'
                                    ),
                                ]
                            ),
                            zones=ZonesInFrameRelStructure(
                                choice=[
                                    GeneralZone(
                                        id='bar:foo3',
                                        version='001',
                                        members=PointRefsRelStructure(
                                            choice=[
                                                WirePointRef(
                                                    value='',
                                                    version='001',
                                                    ref='bar:foo'
                                                ),
                                            ]
                                        ),
                                        projections=ProjectionsRelStructure(
                                            projection_ref_or_projection=[
                                                PointProjection(
                                                    id='bar:foo',
                                                    version='001',
                                                    project_to_point_ref=PointRefStructure(
                                                        value='',
                                                        version='001',
                                                        ref='bar:foo'
                                                    )
                                                ),
                                                ZoneProjection(
                                                    id='bar:foo',
                                                    version='001',
                                                    projected_zone_ref=ZoneRefStructure(
                                                        value='',
                                                        version='001',
                                                        ref='bar:foo'
                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                ]
                            ),
                            blacklists=BlacklistsInFrameRelStructure(
                                blacklist=[
                                    Blacklist(
                                        id='bar:foo',
                                        version='001'
                                    ),
                                ]
                            ),
                            whitelists=WhitelistsInFrameRelStructure(
                                whitelist=[
                                    Whitelist(
                                        id='bar:foo',
                                        version='001'
                                    ),
                                ]
                            ),
                            booking_arrangements=BookingArrangementsInFrameRelStructure(
                                booking_arrangement=[
                                    BookingArrangement(
                                        id='bar:foo',
                                        version='001'
                                    ),
                                ]
                            ),
                            service_booking_arrangements=ServiceBookingArrangementsInFrameRelStructure(
                                service_booking_arrangement=[
                                    ServiceBookingArrangement(
                                        id='bar:foo',
                                        version='001'
                                    ),
                                ]
                            )
                        ),
                        InfrastructureFrame(
                            id='bar:foo',
                            version='001',
                            name=MultilingualString(
                                content=[
                                    'My Network  (V1) ',
                                ]
                            ),
                            junctions=InfrastructureJunctionsInFrameRelStructure(
                                railway_junction_or_road_junction_or_wire_junction=[
                                    WireJunction(
                                        id='bar:foo',
                                        version='001',
                                        name=MultilingualString(
                                            content=[
                                                'POINT',
                                            ]
                                        )
                                    ),
                                    RailwayJunction(
                                        id='bar:foo1',
                                        version='001',
                                        name=MultilingualString(
                                            content=[
                                                'POINT',
                                            ]
                                        )
                                    ),
                                    RoadJunction(
                                        id='bar:foo2',
                                        version='001',
                                        name=MultilingualString(
                                            content=[
                                                'POINT',
                                            ]
                                        )
                                    ),
                                ]
                            ),
                            elements=InfrastructureElementsInFrameRelStructure(
                                railway_element_or_road_element_or_wire_element=[
                                    WireElement(
                                        id='bar:foo',
                                        version='001',
                                        name=MultilingualString(
                                            content=[
                                                'LINK',
                                            ]
                                        ),
                                        from_point_ref=WirePointRefStructure(
                                            value='',
                                            version='001',
                                            ref='bar:foo'
                                        ),
                                        to_point_ref=WirePointRefStructure(
                                            value='',
                                            version='001',
                                            ref='bar:foo'
                                        )
                                    ),
                                    RailwayElement(
                                        id='bar:foo1',
                                        version='001',
                                        name=MultilingualString(
                                            content=[
                                                'LINK',
                                            ]
                                        ),
                                        from_point_ref=RailwayPointRefStructure(
                                            value='',
                                            version='001',
                                            ref='bar:foo1'
                                        ),
                                        to_point_ref=RailwayPointRefStructure(
                                            value='',
                                            version='001',
                                            ref='bar:foo1'
                                        )
                                    ),
                                    RoadElement(
                                        id='bar:foo2',
                                        version='001',
                                        name=MultilingualString(
                                            content=[
                                                'LINK',
                                            ]
                                        ),
                                        from_point_ref=RoadPointRefStructure(
                                            value='',
                                            version='001',
                                            ref='bar:foo2'
                                        ),
                                        to_point_ref=RoadPointRefStructure(
                                            value='',
                                            version='001',
                                            ref='bar:foo2'
                                        )
                                    ),
                                ]
                            ),
                            activation_points=ActivationPointsInFrameRelStructure(
                                activation_point_dummy=[
                                    ActivationPoint(
                                        id='bar:foo3',
                                        version='001'
                                    ),
                                    BeaconPoint(
                                        id='bar:foo4',
                                        version='001'
                                    ),
                                ]
                            )
                        ),
                        SiteFrame(
                            id='bar:foo',
                            version='001',
                            topographic_places=TopographicPlacesInFrameRelStructure(
                                topographic_place=[
                                    TopographicPlace(
                                        id='bar:foo1',
                                        version='001',
                                        descriptor=TopographicPlaceDescriptorVersionedChildStructure(
                                            name=MultilingualString(
                                                content=[
                                                    'ZONE',
                                                ]
                                            )
                                        )
                                    ),
                                ]
                            ),
                            groups_of_stop_places=GroupsOfStopPlacesInFrameRelStructure(
                                group_of_stop_places=[
                                    GroupOfStopPlaces(
                                        id='bar:foo',
                                        version='001'
                                    ),
                                ]
                            ),
                            stop_places=StopPlacesInFrameRelStructure(
                                stop_place=[
                                    StopPlace(
                                        id='bar:foo2',
                                        version='001',
                                        name=MultilingualString(
                                            content=[
                                                'ZONE',
                                            ]
                                        ),
                                        entrances=SiteEntrancesRelStructure(
                                            parking_entrance_ref_or_entrance_ref_or_entrance=[
                                                StopPlaceEntrance(
                                                    id='bar:foo6',
                                                    version='001'
                                                ),
                                            ]
                                        ),
                                        equipment_places=EquipmentPlacesRelStructure(
                                            equipment_place_ref_or_equipment_place=[
                                                EquipmentPlace(
                                                    id='bar:foo2-x',
                                                    version='001',
                                                    name=MultilingualString(
                                                        content=[
                                                            'ZONE',
                                                        ]
                                                    ),
                                                    place_equipments=EquipmentsRelStructure(
                                                        choice=[
                                                            HeadingSign(
                                                                id='bar:foo2',
                                                                version='001',
                                                                place_name=MultilingualString(
                                                                    content=[
                                                                        'SIGN',
                                                                    ]
                                                                )
                                                            ),
                                                            PlaceLighting(
                                                                id='bar:foo2',
                                                                version='002'
                                                            ),
                                                        ]
                                                    )
                                                ),
                                            ]
                                        ),
                                        quays=QuaysRelStructure(
                                            taxi_stand_ref_or_quay_ref_or_quay=[
                                                Quay(
                                                    id='bar:foo2-a',
                                                    version='001',
                                                    name=MultilingualString(
                                                        content=[
                                                            'ZONE',
                                                        ]
                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                    StopPlace(
                                        id='bar:foo2-bis',
                                        version='001',
                                        name=MultilingualString(
                                            content=[
                                                'ZONE',
                                            ]
                                        )
                                    ),
                                ]
                            ),
                            flexible_stop_places=FlexibleStopPlacesInFrameRelStructure(
                                flexible_stop_place=[
                                    FlexibleStopPlace(
                                        id='bar:foo3',
                                        version='001',
                                        name=MultilingualString(
                                            content=[
                                                'ZONE',
                                            ]
                                        )
                                    ),
                                ]
                            ),
                            points_of_interest=PointsOfInterestInFrameRelStructure(
                                point_of_interest=[
                                    PointOfInterest(
                                        id='bar:foo4',
                                        version='001',
                                        name=MultilingualString(
                                            content=[
                                                'ZONE',
                                            ]
                                        )
                                    ),
                                ]
                            ),
                            parkings=ParkingsInFrameRelStructure(
                                parking_dummy=[
                                    Parking(
                                        id='bar:foo5',
                                        version='001',
                                        name=MultilingualString(
                                            content=[
                                                'ZONE',
                                            ]
                                        ),
                                        entrances=SiteEntrancesRelStructure(
                                            parking_entrance_ref_or_entrance_ref_or_entrance=[
                                                ParkingPassengerEntrance(
                                                    id='bar:foo5-a',
                                                    version='001'
                                                ),
                                                ParkingPassengerEntrance(
                                                    id='bar:foo5-b',
                                                    version='001'
                                                ),
                                            ]
                                        ),
                                        parking_properties=ParkingPropertiesRelStructure(
                                            parking_properties=[
                                                ParkingProperties(
                                                    id='bar:foo',
                                                    version='001',
                                                    spaces=ParkingCapacitiesRelStructure(
                                                        parking_capacity_ref_or_parking_capacity=[
                                                            ParkingCapacity(
                                                                id='bar:foo',
                                                                version='001'
                                                            ),
                                                        ]
                                                    )
                                                ),
                                            ]
                                        ),
                                        parking_areas=ParkingAreasRelStructure(
                                            parking_area_ref_or_parking_area_dummy=[
                                                ParkingArea(
                                                    id='bar:foo7',
                                                    version='001',
                                                    name=MultilingualString(
                                                        content=[
                                                            'ZONE',
                                                        ]
                                                    ),
                                                    bays=ParkingBaysRelStructure(
                                                        parking_bay_ref_or_vehicle_sharing_parking_bay_ref_or_parking_bay_dummy=[
                                                            ParkingBay(
                                                                id='bar:foo8',
                                                                version='001',
                                                                name=MultilingualString(
                                                                    content=[
                                                                        'ZONE',
                                                                    ]
                                                                )
                                                            ),
                                                        ]
                                                    )
                                                ),
                                            ]
                                        ),
                                        vehicle_entrances=ParkingEntrancesForVehiclesRelStructure(
                                            parking_entrance_for_vehicles_ref_or_parking_entrance_for_vehicles=[
                                                ParkingEntranceForVehicles(
                                                    id='bar:foo',
                                                    version='001'
                                                ),
                                                ParkingEntranceForVehicles(
                                                    id='bar:foo1',
                                                    version='001'
                                                ),
                                            ]
                                        )
                                    ),
                                ]
                            ),
                            point_of_interest_classifications=PointOfInterestClassificationsInFrameRelStructure(
                                point_of_interest_classification=[
                                    PointOfInterestClassification(
                                        id='bar:foo',
                                        version='001'
                                    ),
                                ]
                            ),
                            tariff_zones=TariffZonesInFrameRelStructure(
                                tariff_zone_dummy=[
                                    TariffZone(
                                        id='bar:foo9',
                                        version='001',
                                        name=MultilingualString(
                                            content=[
                                                'ZONE',
                                            ]
                                        )
                                    ),
                                    FareZone(
                                        id='bar:foo11',
                                        version='001',
                                        name=MultilingualString(
                                            content=[
                                                'ZONE',
                                            ]
                                        )
                                    ),
                                ]
                            ),
                            site_facility_sets=SiteFacilitySetsInFrameRelStructure(
                                site_facility_set=[
                                    SiteFacilitySet(
                                        id='bar:foo',
                                        version='001',
                                        description=MultilingualString(
                                            content=[
                                                'FACILITY SET',
                                            ]
                                        )
                                    ),
                                ]
                            ),
                            recharging_point_assignments=RechargingPointAssignmentsRelStructure(
                                recharging_point_assignment=[
                                    RechargingPointAssignment(
                                        id='bar:foo',
                                        version='001',
                                        description=MultilingualString(
                                            content=[
                                                'RECHARGIG POINT ASSIGNMENT',
                                            ]
                                        )
                                    ),
                                ]
                            )
                        ),
                        ServiceFrame(
                            id='bar:foo',
                            version='001',
                            name=MultilingualString(
                                content=[
                                    'FRAME ',
                                ]
                            ),
                            lines=LinesInFrameRelStructure(
                                line_dummy=[
                                    Line(
                                        id='bar:foo',
                                        version='001',
                                        name=MultilingualString(
                                            content=[
                                                'LINE',
                                            ]
                                        )
                                    ),
                                    FlexibleLine(
                                        id='bar:foo1',
                                        version='001',
                                        name=MultilingualString(
                                            content=[
                                                'LINE',
                                            ]
                                        )
                                    ),
                                ]
                            ),
                            groups_of_lines=GroupsOfLinesInFrameRelStructure(
                                group_of_lines=[
                                    GroupOfLines(
                                        id='bar:foo',
                                        version='001'
                                    ),
                                ]
                            ),
                            scheduled_stop_points=ScheduledStopPointsInFrameRelStructure(
                                scheduled_stop_point=[
                                    ScheduledStopPoint(
                                        id='bar:foo5',
                                        version='001',
                                        name=MultilingualString(
                                            content=[
                                                'POINT',
                                            ]
                                        )
                                    ),
                                ]
                            ),
                            service_links=ServiceLinksInFrameRelStructure(
                                service_link=[
                                    ServiceLink(
                                        id='bar:foo3',
                                        version='001',
                                        name=MultilingualString(
                                            content=[
                                                'LINK',
                                            ]
                                        ),
                                        from_point_ref=ScheduledStopPointRefStructure(
                                            value='',
                                            version='001',
                                            ref='bar:foo5'
                                        ),
                                        to_point_ref=ScheduledStopPointRefStructure(
                                            value='',
                                            version='001',
                                            ref='bar:foo5'
                                        )
                                    ),
                                ]
                            ),
                            service_patterns=ServicePatternsInFrameRelStructure(
                                service_pattern_or_journey_pattern_view=[
                                    ServicePattern(
                                        id='bar:foo',
                                        version='001',
                                        name=MultilingualString(
                                            content=[
                                                'JOURNEY PATTERN',
                                            ]
                                        ),
                                        points_in_sequence=StopPointsInJourneyPatternRelStructure(
                                            stop_point_in_journey_pattern=[
                                                StopPointInJourneyPattern(
                                                    id='bar:foo-1',
                                                    version='001',
                                                    scheduled_stop_point_ref=ScheduledStopPointRef(
                                                        value='',
                                                        version='001',
                                                        ref='bar:foo5'
                                                    )
                                                ),
                                                StopPointInJourneyPattern(
                                                    id='bar:foo-2',
                                                    version='001',
                                                    scheduled_stop_point_ref=ScheduledStopPointRef(
                                                        value='',
                                                        version='001',
                                                        ref='bar:foo5'
                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                    ServicePattern(
                                        id='bar:foo-bis',
                                        version='001'
                                    ),
                                ]
                            ),
                            stop_areas=StopAreasInFrameRelStructure(
                                stop_area=[
                                    StopArea(
                                        id='bar:foo',
                                        version='001'
                                    ),
                                ]
                            ),
                            journey_patterns=JourneyPatternsInFrameRelStructure(
                                journey_pattern_dummy=[
                                    JourneyPattern(
                                        id='bar:foo2',
                                        version='001',
                                        name=MultilingualString(
                                            content=[
                                                'JOURNEY PATTERN',
                                            ]
                                        ),
                                        points_in_sequence=PointsInJourneyPatternRelStructure(
                                            point_in_journey_pattern_or_stop_point_in_journey_pattern_or_timing_point_in_journey_pattern=[
                                                TimingPointInJourneyPattern(
                                                    id='bar:foo2-1',
                                                    version='001',
                                                    choice_1=ScheduledStopPointRef(
                                                        value='',
                                                        version='001',
                                                        ref='bar:foo5'
                                                    )
                                                ),
                                                TimingPointInJourneyPattern(
                                                    id='bar:foo2-2',
                                                    version='001',
                                                    choice_1=ScheduledStopPointRef(
                                                        value='',
                                                        version='001',
                                                        ref='bar:foo5'
                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                ]
                            )
                        ),
                        TimetableFrame(
                            id='bar:foo',
                            version='001',
                            name=MultilingualString(
                                content=[
                                    'FRAME ',
                                ]
                            ),
                            vehicle_journeys=JourneysInFrameRelStructure(
                                choice=[
                                    VehicleJourney(
                                        id='bar:foo',
                                        version='001',
                                        name=MultilingualString(
                                            content=[
                                                'JOURNEY',
                                            ]
                                        )
                                    ),
                                    ServiceJourney(
                                        id='bar:foo1',
                                        version='001',
                                        name=MultilingualString(
                                            content=[
                                                'JOURNEY',
                                            ]
                                        )
                                    ),
                                    TemplateServiceJourney(
                                        id='bar:foo2',
                                        version='001',
                                        name=MultilingualString(
                                            content=[
                                                'JOURNEY',
                                            ]
                                        )
                                    ),
                                    SpecialService(
                                        id='bar:foo3',
                                        version='001',
                                        name=MultilingualString(
                                            content=[
                                                'JOURNEY',
                                            ]
                                        )
                                    ),
                                    DatedServiceJourney(
                                        id='bar:foo4',
                                        version='001',
                                        name=MultilingualString(
                                            content=[
                                                'JOURNEY',
                                            ]
                                        ),
                                        operating_day_ref_or_operating_day_view=OperatingDayView(
                                            calendar_date=XmlDate(2024, 11, 30)
                                        )
                                    ),
                                    DeadRun(
                                        id='bar:foo5',
                                        version='001',
                                        name=MultilingualString(
                                            content=[
                                                'JOURNEY',
                                            ]
                                        )
                                    ),
                                ]
                            ),
                            service_facility_sets=ServiceFacilitySetsInFrameRelStructure(
                                service_facility_set=[
                                    ServiceFacilitySet(
                                        id='bar:foo2',
                                        version='001',
                                        description=MultilingualString(
                                            content=[
                                                'FACILITY SET',
                                            ]
                                        )
                                    ),
                                ]
                            )
                        ),
                    ]
                )
            ),
        ]
    )
)
