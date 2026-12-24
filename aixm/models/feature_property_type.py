from __future__ import annotations

from dataclasses import dataclass, field
from typing import ForwardRef

from aixm.models.abstract_feature_type import AbstractFeatureType
from aixm.models.actuate_type import ActuateType
from aixm.models.aerial_refuelling import AerialRefuelling
from aixm.models.aeronautical_ground_light import AeronauticalGroundLight
from aixm.models.air_traffic_control_service import AirTrafficControlService
from aixm.models.air_traffic_management_service import (
    AirTrafficManagementService,
)
from aixm.models.aircraft_ground_service import AircraftGroundService
from aixm.models.aircraft_stand import AircraftStand
from aixm.models.airport_clearance_service import AirportClearanceService
from aixm.models.airport_heliport import AirportHeliport
from aixm.models.airport_heliport_collocation import AirportHeliportCollocation
from aixm.models.airport_hot_spot import AirportHotSpot
from aixm.models.airport_protection_area_marking import (
    AirportProtectionAreaMarking,
)
from aixm.models.airport_supplies_service import AirportSuppliesService
from aixm.models.airspace import Airspace
from aixm.models.airspace_border_crossing import AirspaceBorderCrossing
from aixm.models.aixmbasic_message import AixmbasicMessage
from aixm.models.altimeter_source import AltimeterSource
from aixm.models.angle_indication import AngleIndication
from aixm.models.approach_lighting_system import ApproachLightingSystem
from aixm.models.apron import Apron
from aixm.models.apron_element import ApronElement
from aixm.models.apron_light_system import ApronLightSystem
from aixm.models.apron_marking import ApronMarking
from aixm.models.arresting_gear import ArrestingGear
from aixm.models.arrival_feeder_leg import ArrivalFeederLeg
from aixm.models.arrival_leg import ArrivalLeg
from aixm.models.authority_for_airspace import AuthorityForAirspace
from aixm.models.azimuth import Azimuth
from aixm.models.change_over_point import ChangeOverPoint
from aixm.models.checkpoint_ins import CheckpointIns
from aixm.models.checkpoint_vor import CheckpointVor
from aixm.models.circling_area import CirclingArea
from aixm.models.curve_property_type_1 import (
    CompositeCurve,
    Curve1,
    Curve2,
    ElevatedCurve,
    OrientableCurve,
    Ring,
)
from aixm.models.deicing_area import DeicingArea
from aixm.models.deicing_area_marking import DeicingAreaMarking
from aixm.models.departure_leg import DepartureLeg
from aixm.models.designated_point import DesignatedPoint
from aixm.models.direction import Direction
from aixm.models.direction_finder import DirectionFinder
from aixm.models.distance_indication import DistanceIndication
from aixm.models.dme import Dme
from aixm.models.dynamic_feature import DynamicFeature
from aixm.models.dynamic_feature_collection_type import (
    DynamicFeatureCollection,
)
from aixm.models.elevated_point import ElevatedPoint
from aixm.models.elevated_surface import ElevatedSurface
from aixm.models.elevation import Elevation
from aixm.models.final_leg import FinalLeg
from aixm.models.fire_fighting_service import FireFightingService
from aixm.models.flight_restriction import FlightRestriction
from aixm.models.floating_dock_site import FloatingDockSite
from aixm.models.geo_border import GeoBorder
from aixm.models.geometric_complex import GeometricComplex
from aixm.models.geometry_array_property_type import MultiGeometry
from aixm.models.glidepath import Glidepath
from aixm.models.grid import Grid
from aixm.models.grid_coverage import GridCoverage
from aixm.models.ground_traffic_control_service import (
    GroundTrafficControlService,
)
from aixm.models.guidance_line import GuidanceLine
from aixm.models.guidance_line_light_system import GuidanceLineLightSystem
from aixm.models.guidance_line_marking import GuidanceLineMarking
from aixm.models.holding_assessment import HoldingAssessment
from aixm.models.holding_pattern import HoldingPattern
from aixm.models.information_service import InformationService
from aixm.models.initial_leg import InitialLeg
from aixm.models.instrument_approach_procedure import (
    InstrumentApproachProcedure,
)
from aixm.models.intermediate_leg import IntermediateLeg
from aixm.models.line_string import LineString
from aixm.models.linear_ring import LinearRing
from aixm.models.localizer import Localizer
from aixm.models.marker_beacon import MarkerBeacon
from aixm.models.marking_buoy import MarkingBuoy
from aixm.models.measure_type import MeasureType
from aixm.models.missed_approach_leg import MissedApproachLeg
from aixm.models.multi_curve import MultiCurve
from aixm.models.multi_curve_coverage import MultiCurveCoverage
from aixm.models.multi_point import MultiPoint
from aixm.models.multi_point_coverage import MultiPointCoverage
from aixm.models.multi_solid import MultiSolid
from aixm.models.multi_solid_coverage import MultiSolidCoverage
from aixm.models.multi_surface import MultiSurface
from aixm.models.multi_surface_coverage import MultiSurfaceCoverage
from aixm.models.navaid import Navaid
from aixm.models.navigation_area import NavigationArea
from aixm.models.navigation_area_restriction import NavigationAreaRestriction
from aixm.models.ndb import Ndb
from aixm.models.nil_reason_enumeration_value import NilReasonEnumerationValue
from aixm.models.non_movement_area import NonMovementArea
from aixm.models.obstacle_area import ObstacleArea
from aixm.models.organisation_authority import OrganisationAuthority
from aixm.models.passenger_loading_bridge import PassengerLoadingBridge
from aixm.models.passenger_service import PassengerService
from aixm.models.pilot_controlled_lighting import PilotControlledLighting
from aixm.models.point_1 import Point1
from aixm.models.point_2 import Point2
from aixm.models.polygon import Polygon
from aixm.models.polyhedral_surface import PolyhedralSurface
from aixm.models.precision_approach_radar import PrecisionApproachRadar
from aixm.models.primary_surveillance_radar import PrimarySurveillanceRadar
from aixm.models.procedure_dme import ProcedureDme
from aixm.models.radar_system import RadarSystem
from aixm.models.radio_communication_channel import RadioCommunicationChannel
from aixm.models.radio_frequency_area import RadioFrequencyArea
from aixm.models.rectified_grid import RectifiedGrid
from aixm.models.rectified_grid_coverage import RectifiedGridCoverage
from aixm.models.result_of import ResultOf
from aixm.models.road import Road
from aixm.models.route import Route
from aixm.models.route_dme import RouteDme
from aixm.models.route_segment import RouteSegment
from aixm.models.rules_procedures import RulesProcedures
from aixm.models.runway import Runway
from aixm.models.runway_blast_pad import RunwayBlastPad
from aixm.models.runway_centreline_point import RunwayCentrelinePoint
from aixm.models.runway_direction import RunwayDirection
from aixm.models.runway_direction_light_system import (
    RunwayDirectionLightSystem,
)
from aixm.models.runway_element import RunwayElement
from aixm.models.runway_marking import RunwayMarking
from aixm.models.runway_protect_area import RunwayProtectArea
from aixm.models.runway_protect_area_light_system import (
    RunwayProtectAreaLightSystem,
)
from aixm.models.runway_visual_range import RunwayVisualRange
from aixm.models.safe_altitude_area import SafeAltitudeArea
from aixm.models.sdf import Sdf
from aixm.models.seaplane_landing_area import SeaplaneLandingArea
from aixm.models.seaplane_ramp_site import SeaplaneRampSite
from aixm.models.search_rescue_service import SearchRescueService
from aixm.models.secondary_surveillance_radar import SecondarySurveillanceRadar
from aixm.models.show_type import ShowType
from aixm.models.significant_point_in_airspace import (
    SignificantPointInAirspace,
)
from aixm.models.solid import Solid
from aixm.models.solid_property_type import CompositeSolid
from aixm.models.special_date import SpecialDate
from aixm.models.special_navigation_station import SpecialNavigationStation
from aixm.models.special_navigation_system import SpecialNavigationSystem
from aixm.models.stand_marking import StandMarking
from aixm.models.standard_instrument_arrival import StandardInstrumentArrival
from aixm.models.standard_instrument_departure import (
    StandardInstrumentDeparture,
)
from aixm.models.standard_level_column import StandardLevelColumn
from aixm.models.standard_level_sector import StandardLevelSector
from aixm.models.standard_level_table import StandardLevelTable
from aixm.models.surface_1 import Surface1
from aixm.models.surface_2 import Surface2
from aixm.models.surface_property_type_1 import (
    CompositeSurface,
    OrientableSurface,
    Shell,
)
from aixm.models.survey_control_point import SurveyControlPoint
from aixm.models.tacan import Tacan
from aixm.models.taxi_holding_position import TaxiHoldingPosition
from aixm.models.taxi_holding_position_light_system import (
    TaxiHoldingPositionLightSystem,
)
from aixm.models.taxi_holding_position_marking import (
    TaxiHoldingPositionMarking,
)
from aixm.models.taxiway import Taxiway
from aixm.models.taxiway_element import TaxiwayElement
from aixm.models.taxiway_light_system import TaxiwayLightSystem
from aixm.models.taxiway_marking import TaxiwayMarking
from aixm.models.terminal_arrival_area import TerminalArrivalArea
from aixm.models.tin import Tin
from aixm.models.touch_down_lift_off import TouchDownLiftOff
from aixm.models.touch_down_lift_off_light_system import (
    TouchDownLiftOffLightSystem,
)
from aixm.models.touch_down_lift_off_marking import TouchDownLiftOffMarking
from aixm.models.touch_down_lift_off_safe_area import TouchDownLiftOffSafeArea
from aixm.models.triangulated_surface import TriangulatedSurface
from aixm.models.type_type import TypeType
from aixm.models.unit import Unit
from aixm.models.unplanned_holding import UnplannedHolding
from aixm.models.valid_time import ValidTime
from aixm.models.vertical_structure import VerticalStructure
from aixm.models.visual_glide_slope_indicator import VisualGlideSlopeIndicator
from aixm.models.vor import Vor
from aixm.models.work_area import WorkArea

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class FeaturePropertyType:
    choice: (
        AixmbasicMessage
        | RadarSystem
        | SecondarySurveillanceRadar
        | PrimarySurveillanceRadar
        | PrecisionApproachRadar
        | HoldingAssessment
        | StandardLevelTable
        | StandardLevelSector
        | StandardLevelColumn
        | SpecialDate
        | RadioFrequencyArea
        | GroundTrafficControlService
        | AirTrafficControlService
        | SearchRescueService
        | InformationService
        | AirTrafficManagementService
        | PassengerService
        | FireFightingService
        | AirportSuppliesService
        | AirportClearanceService
        | AircraftGroundService
        | RadioCommunicationChannel
        | PilotControlledLighting
        | RulesProcedures
        | FlightRestriction
        | AirspaceBorderCrossing
        | RouteSegment
        | RouteDme
        | Route
        | ChangeOverPoint
        | DepartureLeg
        | ArrivalLeg
        | MissedApproachLeg
        | IntermediateLeg
        | InitialLeg
        | FinalLeg
        | ArrivalFeederLeg
        | ProcedureDme
        | StandardInstrumentDeparture
        | StandardInstrumentArrival
        | InstrumentApproachProcedure
        | NavigationAreaRestriction
        | SafeAltitudeArea
        | NavigationArea
        | CirclingArea
        | TerminalArrivalArea
        | Unit
        | OrganisationAuthority
        | VerticalStructure
        | ObstacleArea
        | AeronauticalGroundLight
        | SignificantPointInAirspace
        | DesignatedPoint
        | DistanceIndication
        | AngleIndication
        | SpecialNavigationSystem
        | SpecialNavigationStation
        | CheckpointVor
        | CheckpointIns
        | Vor
        | Tacan
        | Sdf
        | Ndb
        | MarkerBeacon
        | Localizer
        | Glidepath
        | Elevation
        | Dme
        | DirectionFinder
        | Azimuth
        | Navaid
        | UnplannedHolding
        | HoldingPattern
        | GeoBorder
        | AuthorityForAirspace
        | Airspace
        | TaxiwayElement
        | Taxiway
        | TaxiHoldingPosition
        | GuidanceLine
        | SeaplaneRampSite
        | SeaplaneLandingArea
        | MarkingBuoy
        | FloatingDockSite
        | RunwayVisualRange
        | RunwayElement
        | RunwayDirection
        | RunwayCentrelinePoint
        | RunwayBlastPad
        | Runway
        | ArrestingGear
        | TouchDownLiftOffMarking
        | TaxiwayMarking
        | TaxiHoldingPositionMarking
        | StandMarking
        | RunwayMarking
        | GuidanceLineMarking
        | DeicingAreaMarking
        | ApronMarking
        | AirportProtectionAreaMarking
        | VisualGlideSlopeIndicator
        | TouchDownLiftOffLightSystem
        | TaxiwayLightSystem
        | TaxiHoldingPositionLightSystem
        | RunwayProtectAreaLightSystem
        | RunwayDirectionLightSystem
        | GuidanceLineLightSystem
        | ApronLightSystem
        | ApproachLightingSystem
        | TouchDownLiftOff
        | Road
        | PassengerLoadingBridge
        | DeicingArea
        | ApronElement
        | Apron
        | AircraftStand
        | WorkArea
        | SurveyControlPoint
        | NonMovementArea
        | AltimeterSource
        | AirportHotSpot
        | RunwayProtectArea
        | TouchDownLiftOffSafeArea
        | AirportHeliportCollocation
        | AirportHeliport
        | AerialRefuelling
        | FeatureCollection
        | DirectedObservationAtDistance
        | DirectedObservation
        | Observation
        | RectifiedGridCoverage
        | GridCoverage
        | MultiSolidCoverage
        | MultiSurfaceCoverage
        | MultiCurveCoverage
        | MultiPointCoverage
        | DynamicFeatureCollection
        | DynamicFeature
        | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "AIXMBasicMessage",
                    "type": AixmbasicMessage,
                    "namespace": "http://www.aixm.aero/schema/5.1.1/message",
                },
                {
                    "name": "RadarSystem",
                    "type": RadarSystem,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "SecondarySurveillanceRadar",
                    "type": SecondarySurveillanceRadar,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "PrimarySurveillanceRadar",
                    "type": PrimarySurveillanceRadar,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "PrecisionApproachRadar",
                    "type": PrecisionApproachRadar,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "HoldingAssessment",
                    "type": HoldingAssessment,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "StandardLevelTable",
                    "type": StandardLevelTable,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "StandardLevelSector",
                    "type": StandardLevelSector,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "StandardLevelColumn",
                    "type": StandardLevelColumn,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "SpecialDate",
                    "type": SpecialDate,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "RadioFrequencyArea",
                    "type": RadioFrequencyArea,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "GroundTrafficControlService",
                    "type": GroundTrafficControlService,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "AirTrafficControlService",
                    "type": AirTrafficControlService,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "SearchRescueService",
                    "type": SearchRescueService,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "InformationService",
                    "type": InformationService,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "AirTrafficManagementService",
                    "type": AirTrafficManagementService,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "PassengerService",
                    "type": PassengerService,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "FireFightingService",
                    "type": FireFightingService,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "AirportSuppliesService",
                    "type": AirportSuppliesService,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "AirportClearanceService",
                    "type": AirportClearanceService,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "AircraftGroundService",
                    "type": AircraftGroundService,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "RadioCommunicationChannel",
                    "type": RadioCommunicationChannel,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "PilotControlledLighting",
                    "type": PilotControlledLighting,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "RulesProcedures",
                    "type": RulesProcedures,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "FlightRestriction",
                    "type": FlightRestriction,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "AirspaceBorderCrossing",
                    "type": AirspaceBorderCrossing,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "RouteSegment",
                    "type": RouteSegment,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "RouteDME",
                    "type": RouteDme,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "Route",
                    "type": Route,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "ChangeOverPoint",
                    "type": ChangeOverPoint,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "DepartureLeg",
                    "type": DepartureLeg,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "ArrivalLeg",
                    "type": ArrivalLeg,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "MissedApproachLeg",
                    "type": MissedApproachLeg,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "IntermediateLeg",
                    "type": IntermediateLeg,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "InitialLeg",
                    "type": InitialLeg,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "FinalLeg",
                    "type": FinalLeg,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "ArrivalFeederLeg",
                    "type": ArrivalFeederLeg,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "ProcedureDME",
                    "type": ProcedureDme,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "StandardInstrumentDeparture",
                    "type": StandardInstrumentDeparture,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "StandardInstrumentArrival",
                    "type": StandardInstrumentArrival,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "InstrumentApproachProcedure",
                    "type": InstrumentApproachProcedure,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "NavigationAreaRestriction",
                    "type": NavigationAreaRestriction,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "SafeAltitudeArea",
                    "type": SafeAltitudeArea,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "NavigationArea",
                    "type": NavigationArea,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "CirclingArea",
                    "type": CirclingArea,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "TerminalArrivalArea",
                    "type": TerminalArrivalArea,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "Unit",
                    "type": Unit,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "OrganisationAuthority",
                    "type": OrganisationAuthority,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "VerticalStructure",
                    "type": VerticalStructure,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "ObstacleArea",
                    "type": ObstacleArea,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "AeronauticalGroundLight",
                    "type": AeronauticalGroundLight,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "SignificantPointInAirspace",
                    "type": SignificantPointInAirspace,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "DesignatedPoint",
                    "type": DesignatedPoint,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "DistanceIndication",
                    "type": DistanceIndication,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "AngleIndication",
                    "type": AngleIndication,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "SpecialNavigationSystem",
                    "type": SpecialNavigationSystem,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "SpecialNavigationStation",
                    "type": SpecialNavigationStation,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "CheckpointVOR",
                    "type": CheckpointVor,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "CheckpointINS",
                    "type": CheckpointIns,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "VOR",
                    "type": Vor,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "TACAN",
                    "type": Tacan,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "SDF",
                    "type": Sdf,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "NDB",
                    "type": Ndb,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "MarkerBeacon",
                    "type": MarkerBeacon,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "Localizer",
                    "type": Localizer,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "Glidepath",
                    "type": Glidepath,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "Elevation",
                    "type": Elevation,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "DME",
                    "type": Dme,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "DirectionFinder",
                    "type": DirectionFinder,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "Azimuth",
                    "type": Azimuth,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "Navaid",
                    "type": Navaid,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "UnplannedHolding",
                    "type": UnplannedHolding,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "HoldingPattern",
                    "type": HoldingPattern,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "GeoBorder",
                    "type": GeoBorder,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "AuthorityForAirspace",
                    "type": AuthorityForAirspace,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "Airspace",
                    "type": Airspace,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "TaxiwayElement",
                    "type": TaxiwayElement,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "Taxiway",
                    "type": Taxiway,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "TaxiHoldingPosition",
                    "type": TaxiHoldingPosition,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "GuidanceLine",
                    "type": GuidanceLine,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "SeaplaneRampSite",
                    "type": SeaplaneRampSite,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "SeaplaneLandingArea",
                    "type": SeaplaneLandingArea,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "MarkingBuoy",
                    "type": MarkingBuoy,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "FloatingDockSite",
                    "type": FloatingDockSite,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "RunwayVisualRange",
                    "type": RunwayVisualRange,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "RunwayElement",
                    "type": RunwayElement,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "RunwayDirection",
                    "type": RunwayDirection,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "RunwayCentrelinePoint",
                    "type": RunwayCentrelinePoint,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "RunwayBlastPad",
                    "type": RunwayBlastPad,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "Runway",
                    "type": Runway,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "ArrestingGear",
                    "type": ArrestingGear,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "TouchDownLiftOffMarking",
                    "type": TouchDownLiftOffMarking,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "TaxiwayMarking",
                    "type": TaxiwayMarking,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "TaxiHoldingPositionMarking",
                    "type": TaxiHoldingPositionMarking,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "StandMarking",
                    "type": StandMarking,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "RunwayMarking",
                    "type": RunwayMarking,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "GuidanceLineMarking",
                    "type": GuidanceLineMarking,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "DeicingAreaMarking",
                    "type": DeicingAreaMarking,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "ApronMarking",
                    "type": ApronMarking,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "AirportProtectionAreaMarking",
                    "type": AirportProtectionAreaMarking,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "VisualGlideSlopeIndicator",
                    "type": VisualGlideSlopeIndicator,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "TouchDownLiftOffLightSystem",
                    "type": TouchDownLiftOffLightSystem,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "TaxiwayLightSystem",
                    "type": TaxiwayLightSystem,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "TaxiHoldingPositionLightSystem",
                    "type": TaxiHoldingPositionLightSystem,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "RunwayProtectAreaLightSystem",
                    "type": RunwayProtectAreaLightSystem,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "RunwayDirectionLightSystem",
                    "type": RunwayDirectionLightSystem,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "GuidanceLineLightSystem",
                    "type": GuidanceLineLightSystem,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "ApronLightSystem",
                    "type": ApronLightSystem,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "ApproachLightingSystem",
                    "type": ApproachLightingSystem,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "TouchDownLiftOff",
                    "type": TouchDownLiftOff,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "Road",
                    "type": Road,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "PassengerLoadingBridge",
                    "type": PassengerLoadingBridge,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "DeicingArea",
                    "type": DeicingArea,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "ApronElement",
                    "type": ApronElement,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "Apron",
                    "type": Apron,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "AircraftStand",
                    "type": AircraftStand,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "WorkArea",
                    "type": WorkArea,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "SurveyControlPoint",
                    "type": SurveyControlPoint,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "NonMovementArea",
                    "type": NonMovementArea,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "AltimeterSource",
                    "type": AltimeterSource,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "AirportHotSpot",
                    "type": AirportHotSpot,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "RunwayProtectArea",
                    "type": RunwayProtectArea,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "TouchDownLiftOffSafeArea",
                    "type": TouchDownLiftOffSafeArea,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "AirportHeliportCollocation",
                    "type": AirportHeliportCollocation,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "AirportHeliport",
                    "type": AirportHeliport,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "AerialRefuelling",
                    "type": AerialRefuelling,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "FeatureCollection",
                    "type": ForwardRef("FeatureCollection"),
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "DirectedObservationAtDistance",
                    "type": ForwardRef("DirectedObservationAtDistance"),
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "DirectedObservation",
                    "type": ForwardRef("DirectedObservation"),
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "Observation",
                    "type": ForwardRef("Observation"),
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "RectifiedGridCoverage",
                    "type": RectifiedGridCoverage,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "GridCoverage",
                    "type": GridCoverage,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "MultiSolidCoverage",
                    "type": MultiSolidCoverage,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "MultiSurfaceCoverage",
                    "type": MultiSurfaceCoverage,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "MultiCurveCoverage",
                    "type": MultiCurveCoverage,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "MultiPointCoverage",
                    "type": MultiPointCoverage,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "DynamicFeatureCollection",
                    "type": DynamicFeatureCollection,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "DynamicFeature",
                    "type": DynamicFeature,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
            ),
        },
    )
    owns: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
    type_value: TypeType = field(
        init=False,
        default=TypeType.SIMPLE,
        metadata={
            "name": "type",
            "type": "Attribute",
            "namespace": "http://www.w3.org/1999/xlink",
        },
    )
    href: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://www.w3.org/1999/xlink",
        },
    )
    role: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://www.w3.org/1999/xlink",
            "min_length": 1,
        },
    )
    arcrole: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://www.w3.org/1999/xlink",
            "min_length": 1,
        },
    )
    title: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://www.w3.org/1999/xlink",
        },
    )
    show: ShowType | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://www.w3.org/1999/xlink",
        },
    )
    actuate: ActuateType | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://www.w3.org/1999/xlink",
        },
    )
    nil_reason: str | NilReasonEnumerationValue | None = field(
        default=None,
        metadata={
            "name": "nilReason",
            "type": "Attribute",
            "pattern": r"other:\w{2,}",
        },
    )
    remote_schema: str | None = field(
        default=None,
        metadata={
            "name": "remoteSchema",
            "type": "Attribute",
            "namespace": "http://www.opengis.net/gml/3.2",
        },
    )


@dataclass(kw_only=True)
class ObservationType(AbstractFeatureType):
    valid_time: ValidTime = field(
        metadata={
            "name": "validTime",
            "type": "Element",
            "namespace": "http://www.opengis.net/gml/3.2",
        }
    )
    using: Using | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.opengis.net/gml/3.2",
        },
    )
    subject_or_target: Subject | Target | None = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "subject",
                    "type": ForwardRef("Subject"),
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "target",
                    "type": ForwardRef("Target"),
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
            ),
        },
    )
    result_of: ResultOf = field(
        metadata={
            "name": "resultOf",
            "type": "Element",
            "namespace": "http://www.opengis.net/gml/3.2",
        }
    )


@dataclass(kw_only=True)
class DirectedObservationType(ObservationType):
    direction: Direction = field(
        metadata={
            "type": "Element",
            "namespace": "http://www.opengis.net/gml/3.2",
        }
    )


@dataclass(kw_only=True)
class Observation(ObservationType):
    """
    The content model is a straightforward extension of
    gml:AbstractFeatureType; it automatically has the gml:identifier,
    gml:description, gml:descriptionReference, gml:name, and gml:boundedBy
    properties.

    The gml:validTime element describes the time of the observation. Note
    that this may be a time instant or a time period. The gml:using
    property contains or references a description of a sensor, instrument
    or procedure used for the observation. The gml:target property contains
    or references the specimen, region or station which is the object of
    the observation. This property is particularly useful for remote
    observations, such as photographs, where a generic location property
    might apply to the location of the camera or the location of the field
    of view, and thus may be ambiguous. The gml:subject element is provided
    as a convenient synonym for gml:target. This is the term commonly used
    in phtotography. The gml:resultOf property indicates the result of the
    observation. The value may be inline, or a reference to a value
    elsewhere.
    """

    class Meta:
        namespace = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class FeatureMember(FeaturePropertyType):
    class Meta:
        name = "featureMember"
        namespace = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class DirectedObservation(DirectedObservationType):
    """
    A gml:DirectedObservation is the same as an observation except that it
    adds an additional gml:direction property.

    This is the direction in which the observation was acquired. Clearly
    this applies only to certain types of observations such as visual
    observations by people, or observations obtained from terrestrial
    cameras.
    """

    class Meta:
        namespace = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class DirectedObservationAtDistanceType(DirectedObservationType):
    distance: MeasureType = field(
        metadata={
            "type": "Element",
            "namespace": "http://www.opengis.net/gml/3.2",
        }
    )


@dataclass(kw_only=True)
class DirectedObservationAtDistance(DirectedObservationAtDistanceType):
    """
    gml:DirectedObservationAtDistance adds an additional distance property.

    This is the distance from the observer to the subject of the
    observation. Clearly this applies only to certain types of observations
    such as visual observations by people, or observations obtained from
    terrestrial cameras.
    """

    class Meta:
        namespace = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class FeatureArrayPropertyType:
    choice: list[
        AixmbasicMessage
        | RadarSystem
        | SecondarySurveillanceRadar
        | PrimarySurveillanceRadar
        | PrecisionApproachRadar
        | HoldingAssessment
        | StandardLevelTable
        | StandardLevelSector
        | StandardLevelColumn
        | SpecialDate
        | RadioFrequencyArea
        | GroundTrafficControlService
        | AirTrafficControlService
        | SearchRescueService
        | InformationService
        | AirTrafficManagementService
        | PassengerService
        | FireFightingService
        | AirportSuppliesService
        | AirportClearanceService
        | AircraftGroundService
        | RadioCommunicationChannel
        | PilotControlledLighting
        | RulesProcedures
        | FlightRestriction
        | AirspaceBorderCrossing
        | RouteSegment
        | RouteDme
        | Route
        | ChangeOverPoint
        | DepartureLeg
        | ArrivalLeg
        | MissedApproachLeg
        | IntermediateLeg
        | InitialLeg
        | FinalLeg
        | ArrivalFeederLeg
        | ProcedureDme
        | StandardInstrumentDeparture
        | StandardInstrumentArrival
        | InstrumentApproachProcedure
        | NavigationAreaRestriction
        | SafeAltitudeArea
        | NavigationArea
        | CirclingArea
        | TerminalArrivalArea
        | Unit
        | OrganisationAuthority
        | VerticalStructure
        | ObstacleArea
        | AeronauticalGroundLight
        | SignificantPointInAirspace
        | DesignatedPoint
        | DistanceIndication
        | AngleIndication
        | SpecialNavigationSystem
        | SpecialNavigationStation
        | CheckpointVor
        | CheckpointIns
        | Vor
        | Tacan
        | Sdf
        | Ndb
        | MarkerBeacon
        | Localizer
        | Glidepath
        | Elevation
        | Dme
        | DirectionFinder
        | Azimuth
        | Navaid
        | UnplannedHolding
        | HoldingPattern
        | GeoBorder
        | AuthorityForAirspace
        | Airspace
        | TaxiwayElement
        | Taxiway
        | TaxiHoldingPosition
        | GuidanceLine
        | SeaplaneRampSite
        | SeaplaneLandingArea
        | MarkingBuoy
        | FloatingDockSite
        | RunwayVisualRange
        | RunwayElement
        | RunwayDirection
        | RunwayCentrelinePoint
        | RunwayBlastPad
        | Runway
        | ArrestingGear
        | TouchDownLiftOffMarking
        | TaxiwayMarking
        | TaxiHoldingPositionMarking
        | StandMarking
        | RunwayMarking
        | GuidanceLineMarking
        | DeicingAreaMarking
        | ApronMarking
        | AirportProtectionAreaMarking
        | VisualGlideSlopeIndicator
        | TouchDownLiftOffLightSystem
        | TaxiwayLightSystem
        | TaxiHoldingPositionLightSystem
        | RunwayProtectAreaLightSystem
        | RunwayDirectionLightSystem
        | GuidanceLineLightSystem
        | ApronLightSystem
        | ApproachLightingSystem
        | TouchDownLiftOff
        | Road
        | PassengerLoadingBridge
        | DeicingArea
        | ApronElement
        | Apron
        | AircraftStand
        | WorkArea
        | SurveyControlPoint
        | NonMovementArea
        | AltimeterSource
        | AirportHotSpot
        | RunwayProtectArea
        | TouchDownLiftOffSafeArea
        | AirportHeliportCollocation
        | AirportHeliport
        | AerialRefuelling
        | FeatureCollection
        | DirectedObservationAtDistance
        | DirectedObservation
        | Observation
        | RectifiedGridCoverage
        | GridCoverage
        | MultiSolidCoverage
        | MultiSurfaceCoverage
        | MultiCurveCoverage
        | MultiPointCoverage
        | DynamicFeatureCollection
        | DynamicFeature
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "AIXMBasicMessage",
                    "type": AixmbasicMessage,
                    "namespace": "http://www.aixm.aero/schema/5.1.1/message",
                },
                {
                    "name": "RadarSystem",
                    "type": RadarSystem,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "SecondarySurveillanceRadar",
                    "type": SecondarySurveillanceRadar,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "PrimarySurveillanceRadar",
                    "type": PrimarySurveillanceRadar,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "PrecisionApproachRadar",
                    "type": PrecisionApproachRadar,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "HoldingAssessment",
                    "type": HoldingAssessment,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "StandardLevelTable",
                    "type": StandardLevelTable,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "StandardLevelSector",
                    "type": StandardLevelSector,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "StandardLevelColumn",
                    "type": StandardLevelColumn,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "SpecialDate",
                    "type": SpecialDate,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "RadioFrequencyArea",
                    "type": RadioFrequencyArea,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "GroundTrafficControlService",
                    "type": GroundTrafficControlService,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "AirTrafficControlService",
                    "type": AirTrafficControlService,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "SearchRescueService",
                    "type": SearchRescueService,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "InformationService",
                    "type": InformationService,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "AirTrafficManagementService",
                    "type": AirTrafficManagementService,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "PassengerService",
                    "type": PassengerService,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "FireFightingService",
                    "type": FireFightingService,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "AirportSuppliesService",
                    "type": AirportSuppliesService,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "AirportClearanceService",
                    "type": AirportClearanceService,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "AircraftGroundService",
                    "type": AircraftGroundService,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "RadioCommunicationChannel",
                    "type": RadioCommunicationChannel,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "PilotControlledLighting",
                    "type": PilotControlledLighting,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "RulesProcedures",
                    "type": RulesProcedures,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "FlightRestriction",
                    "type": FlightRestriction,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "AirspaceBorderCrossing",
                    "type": AirspaceBorderCrossing,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "RouteSegment",
                    "type": RouteSegment,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "RouteDME",
                    "type": RouteDme,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "Route",
                    "type": Route,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "ChangeOverPoint",
                    "type": ChangeOverPoint,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "DepartureLeg",
                    "type": DepartureLeg,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "ArrivalLeg",
                    "type": ArrivalLeg,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "MissedApproachLeg",
                    "type": MissedApproachLeg,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "IntermediateLeg",
                    "type": IntermediateLeg,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "InitialLeg",
                    "type": InitialLeg,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "FinalLeg",
                    "type": FinalLeg,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "ArrivalFeederLeg",
                    "type": ArrivalFeederLeg,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "ProcedureDME",
                    "type": ProcedureDme,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "StandardInstrumentDeparture",
                    "type": StandardInstrumentDeparture,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "StandardInstrumentArrival",
                    "type": StandardInstrumentArrival,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "InstrumentApproachProcedure",
                    "type": InstrumentApproachProcedure,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "NavigationAreaRestriction",
                    "type": NavigationAreaRestriction,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "SafeAltitudeArea",
                    "type": SafeAltitudeArea,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "NavigationArea",
                    "type": NavigationArea,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "CirclingArea",
                    "type": CirclingArea,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "TerminalArrivalArea",
                    "type": TerminalArrivalArea,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "Unit",
                    "type": Unit,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "OrganisationAuthority",
                    "type": OrganisationAuthority,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "VerticalStructure",
                    "type": VerticalStructure,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "ObstacleArea",
                    "type": ObstacleArea,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "AeronauticalGroundLight",
                    "type": AeronauticalGroundLight,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "SignificantPointInAirspace",
                    "type": SignificantPointInAirspace,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "DesignatedPoint",
                    "type": DesignatedPoint,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "DistanceIndication",
                    "type": DistanceIndication,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "AngleIndication",
                    "type": AngleIndication,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "SpecialNavigationSystem",
                    "type": SpecialNavigationSystem,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "SpecialNavigationStation",
                    "type": SpecialNavigationStation,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "CheckpointVOR",
                    "type": CheckpointVor,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "CheckpointINS",
                    "type": CheckpointIns,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "VOR",
                    "type": Vor,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "TACAN",
                    "type": Tacan,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "SDF",
                    "type": Sdf,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "NDB",
                    "type": Ndb,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "MarkerBeacon",
                    "type": MarkerBeacon,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "Localizer",
                    "type": Localizer,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "Glidepath",
                    "type": Glidepath,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "Elevation",
                    "type": Elevation,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "DME",
                    "type": Dme,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "DirectionFinder",
                    "type": DirectionFinder,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "Azimuth",
                    "type": Azimuth,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "Navaid",
                    "type": Navaid,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "UnplannedHolding",
                    "type": UnplannedHolding,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "HoldingPattern",
                    "type": HoldingPattern,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "GeoBorder",
                    "type": GeoBorder,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "AuthorityForAirspace",
                    "type": AuthorityForAirspace,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "Airspace",
                    "type": Airspace,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "TaxiwayElement",
                    "type": TaxiwayElement,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "Taxiway",
                    "type": Taxiway,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "TaxiHoldingPosition",
                    "type": TaxiHoldingPosition,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "GuidanceLine",
                    "type": GuidanceLine,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "SeaplaneRampSite",
                    "type": SeaplaneRampSite,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "SeaplaneLandingArea",
                    "type": SeaplaneLandingArea,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "MarkingBuoy",
                    "type": MarkingBuoy,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "FloatingDockSite",
                    "type": FloatingDockSite,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "RunwayVisualRange",
                    "type": RunwayVisualRange,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "RunwayElement",
                    "type": RunwayElement,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "RunwayDirection",
                    "type": RunwayDirection,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "RunwayCentrelinePoint",
                    "type": RunwayCentrelinePoint,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "RunwayBlastPad",
                    "type": RunwayBlastPad,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "Runway",
                    "type": Runway,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "ArrestingGear",
                    "type": ArrestingGear,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "TouchDownLiftOffMarking",
                    "type": TouchDownLiftOffMarking,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "TaxiwayMarking",
                    "type": TaxiwayMarking,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "TaxiHoldingPositionMarking",
                    "type": TaxiHoldingPositionMarking,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "StandMarking",
                    "type": StandMarking,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "RunwayMarking",
                    "type": RunwayMarking,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "GuidanceLineMarking",
                    "type": GuidanceLineMarking,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "DeicingAreaMarking",
                    "type": DeicingAreaMarking,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "ApronMarking",
                    "type": ApronMarking,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "AirportProtectionAreaMarking",
                    "type": AirportProtectionAreaMarking,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "VisualGlideSlopeIndicator",
                    "type": VisualGlideSlopeIndicator,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "TouchDownLiftOffLightSystem",
                    "type": TouchDownLiftOffLightSystem,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "TaxiwayLightSystem",
                    "type": TaxiwayLightSystem,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "TaxiHoldingPositionLightSystem",
                    "type": TaxiHoldingPositionLightSystem,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "RunwayProtectAreaLightSystem",
                    "type": RunwayProtectAreaLightSystem,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "RunwayDirectionLightSystem",
                    "type": RunwayDirectionLightSystem,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "GuidanceLineLightSystem",
                    "type": GuidanceLineLightSystem,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "ApronLightSystem",
                    "type": ApronLightSystem,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "ApproachLightingSystem",
                    "type": ApproachLightingSystem,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "TouchDownLiftOff",
                    "type": TouchDownLiftOff,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "Road",
                    "type": Road,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "PassengerLoadingBridge",
                    "type": PassengerLoadingBridge,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "DeicingArea",
                    "type": DeicingArea,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "ApronElement",
                    "type": ApronElement,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "Apron",
                    "type": Apron,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "AircraftStand",
                    "type": AircraftStand,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "WorkArea",
                    "type": WorkArea,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "SurveyControlPoint",
                    "type": SurveyControlPoint,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "NonMovementArea",
                    "type": NonMovementArea,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "AltimeterSource",
                    "type": AltimeterSource,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "AirportHotSpot",
                    "type": AirportHotSpot,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "RunwayProtectArea",
                    "type": RunwayProtectArea,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "TouchDownLiftOffSafeArea",
                    "type": TouchDownLiftOffSafeArea,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "AirportHeliportCollocation",
                    "type": AirportHeliportCollocation,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "AirportHeliport",
                    "type": AirportHeliport,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "AerialRefuelling",
                    "type": AerialRefuelling,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "FeatureCollection",
                    "type": ForwardRef("FeatureCollection"),
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "DirectedObservationAtDistance",
                    "type": DirectedObservationAtDistance,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "DirectedObservation",
                    "type": DirectedObservation,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "Observation",
                    "type": Observation,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "RectifiedGridCoverage",
                    "type": RectifiedGridCoverage,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "GridCoverage",
                    "type": GridCoverage,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "MultiSolidCoverage",
                    "type": MultiSolidCoverage,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "MultiSurfaceCoverage",
                    "type": MultiSurfaceCoverage,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "MultiCurveCoverage",
                    "type": MultiCurveCoverage,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "MultiPointCoverage",
                    "type": MultiPointCoverage,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "DynamicFeatureCollection",
                    "type": DynamicFeatureCollection,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "DynamicFeature",
                    "type": DynamicFeature,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
            ),
        },
    )


@dataclass(kw_only=True)
class FeatureMembers(FeatureArrayPropertyType):
    class Meta:
        name = "featureMembers"
        namespace = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class AbstractFeatureCollectionType(AbstractFeatureType):
    feature_member: list[FeatureMember] = field(
        default_factory=list,
        metadata={
            "name": "featureMember",
            "type": "Element",
            "namespace": "http://www.opengis.net/gml/3.2",
        },
    )
    feature_members: FeatureMembers | None = field(
        default=None,
        metadata={
            "name": "featureMembers",
            "type": "Element",
            "namespace": "http://www.opengis.net/gml/3.2",
        },
    )


@dataclass(kw_only=True)
class FeatureCollectionType(AbstractFeatureCollectionType):
    pass


@dataclass(kw_only=True)
class FeatureCollection(FeatureCollectionType):
    class Meta:
        namespace = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class ProcedurePropertyType1:
    class Meta:
        name = "ProcedurePropertyType"

    choice: (
        AixmbasicMessage
        | RadarSystem
        | SecondarySurveillanceRadar
        | PrimarySurveillanceRadar
        | PrecisionApproachRadar
        | HoldingAssessment
        | StandardLevelTable
        | StandardLevelSector
        | StandardLevelColumn
        | SpecialDate
        | RadioFrequencyArea
        | GroundTrafficControlService
        | AirTrafficControlService
        | SearchRescueService
        | InformationService
        | AirTrafficManagementService
        | PassengerService
        | FireFightingService
        | AirportSuppliesService
        | AirportClearanceService
        | AircraftGroundService
        | RadioCommunicationChannel
        | PilotControlledLighting
        | RulesProcedures
        | FlightRestriction
        | AirspaceBorderCrossing
        | RouteSegment
        | RouteDme
        | Route
        | ChangeOverPoint
        | DepartureLeg
        | ArrivalLeg
        | MissedApproachLeg
        | IntermediateLeg
        | InitialLeg
        | FinalLeg
        | ArrivalFeederLeg
        | ProcedureDme
        | StandardInstrumentDeparture
        | StandardInstrumentArrival
        | InstrumentApproachProcedure
        | NavigationAreaRestriction
        | SafeAltitudeArea
        | NavigationArea
        | CirclingArea
        | TerminalArrivalArea
        | Unit
        | OrganisationAuthority
        | VerticalStructure
        | ObstacleArea
        | AeronauticalGroundLight
        | SignificantPointInAirspace
        | DesignatedPoint
        | DistanceIndication
        | AngleIndication
        | SpecialNavigationSystem
        | SpecialNavigationStation
        | CheckpointVor
        | CheckpointIns
        | Vor
        | Tacan
        | Sdf
        | Ndb
        | MarkerBeacon
        | Localizer
        | Glidepath
        | Elevation
        | Dme
        | DirectionFinder
        | Azimuth
        | Navaid
        | UnplannedHolding
        | HoldingPattern
        | GeoBorder
        | AuthorityForAirspace
        | Airspace
        | TaxiwayElement
        | Taxiway
        | TaxiHoldingPosition
        | GuidanceLine
        | SeaplaneRampSite
        | SeaplaneLandingArea
        | MarkingBuoy
        | FloatingDockSite
        | RunwayVisualRange
        | RunwayElement
        | RunwayDirection
        | RunwayCentrelinePoint
        | RunwayBlastPad
        | Runway
        | ArrestingGear
        | TouchDownLiftOffMarking
        | TaxiwayMarking
        | TaxiHoldingPositionMarking
        | StandMarking
        | RunwayMarking
        | GuidanceLineMarking
        | DeicingAreaMarking
        | ApronMarking
        | AirportProtectionAreaMarking
        | VisualGlideSlopeIndicator
        | TouchDownLiftOffLightSystem
        | TaxiwayLightSystem
        | TaxiHoldingPositionLightSystem
        | RunwayProtectAreaLightSystem
        | RunwayDirectionLightSystem
        | GuidanceLineLightSystem
        | ApronLightSystem
        | ApproachLightingSystem
        | TouchDownLiftOff
        | Road
        | PassengerLoadingBridge
        | DeicingArea
        | ApronElement
        | Apron
        | AircraftStand
        | WorkArea
        | SurveyControlPoint
        | NonMovementArea
        | AltimeterSource
        | AirportHotSpot
        | RunwayProtectArea
        | TouchDownLiftOffSafeArea
        | AirportHeliportCollocation
        | AirportHeliport
        | AerialRefuelling
        | FeatureCollection
        | DirectedObservationAtDistance
        | DirectedObservation
        | Observation
        | RectifiedGridCoverage
        | GridCoverage
        | MultiSolidCoverage
        | MultiSurfaceCoverage
        | MultiCurveCoverage
        | MultiPointCoverage
        | DynamicFeatureCollection
        | DynamicFeature
        | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "AIXMBasicMessage",
                    "type": AixmbasicMessage,
                    "namespace": "http://www.aixm.aero/schema/5.1.1/message",
                },
                {
                    "name": "RadarSystem",
                    "type": RadarSystem,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "SecondarySurveillanceRadar",
                    "type": SecondarySurveillanceRadar,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "PrimarySurveillanceRadar",
                    "type": PrimarySurveillanceRadar,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "PrecisionApproachRadar",
                    "type": PrecisionApproachRadar,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "HoldingAssessment",
                    "type": HoldingAssessment,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "StandardLevelTable",
                    "type": StandardLevelTable,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "StandardLevelSector",
                    "type": StandardLevelSector,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "StandardLevelColumn",
                    "type": StandardLevelColumn,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "SpecialDate",
                    "type": SpecialDate,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "RadioFrequencyArea",
                    "type": RadioFrequencyArea,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "GroundTrafficControlService",
                    "type": GroundTrafficControlService,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "AirTrafficControlService",
                    "type": AirTrafficControlService,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "SearchRescueService",
                    "type": SearchRescueService,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "InformationService",
                    "type": InformationService,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "AirTrafficManagementService",
                    "type": AirTrafficManagementService,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "PassengerService",
                    "type": PassengerService,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "FireFightingService",
                    "type": FireFightingService,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "AirportSuppliesService",
                    "type": AirportSuppliesService,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "AirportClearanceService",
                    "type": AirportClearanceService,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "AircraftGroundService",
                    "type": AircraftGroundService,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "RadioCommunicationChannel",
                    "type": RadioCommunicationChannel,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "PilotControlledLighting",
                    "type": PilotControlledLighting,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "RulesProcedures",
                    "type": RulesProcedures,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "FlightRestriction",
                    "type": FlightRestriction,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "AirspaceBorderCrossing",
                    "type": AirspaceBorderCrossing,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "RouteSegment",
                    "type": RouteSegment,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "RouteDME",
                    "type": RouteDme,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "Route",
                    "type": Route,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "ChangeOverPoint",
                    "type": ChangeOverPoint,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "DepartureLeg",
                    "type": DepartureLeg,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "ArrivalLeg",
                    "type": ArrivalLeg,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "MissedApproachLeg",
                    "type": MissedApproachLeg,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "IntermediateLeg",
                    "type": IntermediateLeg,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "InitialLeg",
                    "type": InitialLeg,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "FinalLeg",
                    "type": FinalLeg,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "ArrivalFeederLeg",
                    "type": ArrivalFeederLeg,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "ProcedureDME",
                    "type": ProcedureDme,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "StandardInstrumentDeparture",
                    "type": StandardInstrumentDeparture,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "StandardInstrumentArrival",
                    "type": StandardInstrumentArrival,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "InstrumentApproachProcedure",
                    "type": InstrumentApproachProcedure,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "NavigationAreaRestriction",
                    "type": NavigationAreaRestriction,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "SafeAltitudeArea",
                    "type": SafeAltitudeArea,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "NavigationArea",
                    "type": NavigationArea,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "CirclingArea",
                    "type": CirclingArea,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "TerminalArrivalArea",
                    "type": TerminalArrivalArea,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "Unit",
                    "type": Unit,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "OrganisationAuthority",
                    "type": OrganisationAuthority,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "VerticalStructure",
                    "type": VerticalStructure,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "ObstacleArea",
                    "type": ObstacleArea,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "AeronauticalGroundLight",
                    "type": AeronauticalGroundLight,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "SignificantPointInAirspace",
                    "type": SignificantPointInAirspace,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "DesignatedPoint",
                    "type": DesignatedPoint,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "DistanceIndication",
                    "type": DistanceIndication,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "AngleIndication",
                    "type": AngleIndication,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "SpecialNavigationSystem",
                    "type": SpecialNavigationSystem,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "SpecialNavigationStation",
                    "type": SpecialNavigationStation,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "CheckpointVOR",
                    "type": CheckpointVor,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "CheckpointINS",
                    "type": CheckpointIns,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "VOR",
                    "type": Vor,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "TACAN",
                    "type": Tacan,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "SDF",
                    "type": Sdf,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "NDB",
                    "type": Ndb,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "MarkerBeacon",
                    "type": MarkerBeacon,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "Localizer",
                    "type": Localizer,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "Glidepath",
                    "type": Glidepath,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "Elevation",
                    "type": Elevation,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "DME",
                    "type": Dme,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "DirectionFinder",
                    "type": DirectionFinder,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "Azimuth",
                    "type": Azimuth,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "Navaid",
                    "type": Navaid,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "UnplannedHolding",
                    "type": UnplannedHolding,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "HoldingPattern",
                    "type": HoldingPattern,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "GeoBorder",
                    "type": GeoBorder,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "AuthorityForAirspace",
                    "type": AuthorityForAirspace,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "Airspace",
                    "type": Airspace,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "TaxiwayElement",
                    "type": TaxiwayElement,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "Taxiway",
                    "type": Taxiway,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "TaxiHoldingPosition",
                    "type": TaxiHoldingPosition,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "GuidanceLine",
                    "type": GuidanceLine,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "SeaplaneRampSite",
                    "type": SeaplaneRampSite,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "SeaplaneLandingArea",
                    "type": SeaplaneLandingArea,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "MarkingBuoy",
                    "type": MarkingBuoy,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "FloatingDockSite",
                    "type": FloatingDockSite,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "RunwayVisualRange",
                    "type": RunwayVisualRange,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "RunwayElement",
                    "type": RunwayElement,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "RunwayDirection",
                    "type": RunwayDirection,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "RunwayCentrelinePoint",
                    "type": RunwayCentrelinePoint,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "RunwayBlastPad",
                    "type": RunwayBlastPad,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "Runway",
                    "type": Runway,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "ArrestingGear",
                    "type": ArrestingGear,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "TouchDownLiftOffMarking",
                    "type": TouchDownLiftOffMarking,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "TaxiwayMarking",
                    "type": TaxiwayMarking,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "TaxiHoldingPositionMarking",
                    "type": TaxiHoldingPositionMarking,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "StandMarking",
                    "type": StandMarking,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "RunwayMarking",
                    "type": RunwayMarking,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "GuidanceLineMarking",
                    "type": GuidanceLineMarking,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "DeicingAreaMarking",
                    "type": DeicingAreaMarking,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "ApronMarking",
                    "type": ApronMarking,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "AirportProtectionAreaMarking",
                    "type": AirportProtectionAreaMarking,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "VisualGlideSlopeIndicator",
                    "type": VisualGlideSlopeIndicator,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "TouchDownLiftOffLightSystem",
                    "type": TouchDownLiftOffLightSystem,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "TaxiwayLightSystem",
                    "type": TaxiwayLightSystem,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "TaxiHoldingPositionLightSystem",
                    "type": TaxiHoldingPositionLightSystem,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "RunwayProtectAreaLightSystem",
                    "type": RunwayProtectAreaLightSystem,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "RunwayDirectionLightSystem",
                    "type": RunwayDirectionLightSystem,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "GuidanceLineLightSystem",
                    "type": GuidanceLineLightSystem,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "ApronLightSystem",
                    "type": ApronLightSystem,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "ApproachLightingSystem",
                    "type": ApproachLightingSystem,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "TouchDownLiftOff",
                    "type": TouchDownLiftOff,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "Road",
                    "type": Road,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "PassengerLoadingBridge",
                    "type": PassengerLoadingBridge,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "DeicingArea",
                    "type": DeicingArea,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "ApronElement",
                    "type": ApronElement,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "Apron",
                    "type": Apron,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "AircraftStand",
                    "type": AircraftStand,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "WorkArea",
                    "type": WorkArea,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "SurveyControlPoint",
                    "type": SurveyControlPoint,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "NonMovementArea",
                    "type": NonMovementArea,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "AltimeterSource",
                    "type": AltimeterSource,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "AirportHotSpot",
                    "type": AirportHotSpot,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "RunwayProtectArea",
                    "type": RunwayProtectArea,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "TouchDownLiftOffSafeArea",
                    "type": TouchDownLiftOffSafeArea,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "AirportHeliportCollocation",
                    "type": AirportHeliportCollocation,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "AirportHeliport",
                    "type": AirportHeliport,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "AerialRefuelling",
                    "type": AerialRefuelling,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "FeatureCollection",
                    "type": FeatureCollection,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "DirectedObservationAtDistance",
                    "type": DirectedObservationAtDistance,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "DirectedObservation",
                    "type": DirectedObservation,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "Observation",
                    "type": Observation,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "RectifiedGridCoverage",
                    "type": RectifiedGridCoverage,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "GridCoverage",
                    "type": GridCoverage,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "MultiSolidCoverage",
                    "type": MultiSolidCoverage,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "MultiSurfaceCoverage",
                    "type": MultiSurfaceCoverage,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "MultiCurveCoverage",
                    "type": MultiCurveCoverage,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "MultiPointCoverage",
                    "type": MultiPointCoverage,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "DynamicFeatureCollection",
                    "type": DynamicFeatureCollection,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "DynamicFeature",
                    "type": DynamicFeature,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
            ),
        },
    )
    owns: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
    type_value: TypeType = field(
        init=False,
        default=TypeType.SIMPLE,
        metadata={
            "name": "type",
            "type": "Attribute",
            "namespace": "http://www.w3.org/1999/xlink",
        },
    )
    href: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://www.w3.org/1999/xlink",
        },
    )
    role: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://www.w3.org/1999/xlink",
            "min_length": 1,
        },
    )
    arcrole: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://www.w3.org/1999/xlink",
            "min_length": 1,
        },
    )
    title: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://www.w3.org/1999/xlink",
        },
    )
    show: ShowType | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://www.w3.org/1999/xlink",
        },
    )
    actuate: ActuateType | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://www.w3.org/1999/xlink",
        },
    )
    nil_reason: str | NilReasonEnumerationValue | None = field(
        default=None,
        metadata={
            "name": "nilReason",
            "type": "Attribute",
            "pattern": r"other:\w{2,}",
        },
    )
    remote_schema: str | None = field(
        default=None,
        metadata={
            "name": "remoteSchema",
            "type": "Attribute",
            "namespace": "http://www.opengis.net/gml/3.2",
        },
    )


@dataclass(kw_only=True)
class TargetPropertyType:
    choice: (
        AixmbasicMessage
        | RadarSystem
        | SecondarySurveillanceRadar
        | PrimarySurveillanceRadar
        | PrecisionApproachRadar
        | HoldingAssessment
        | StandardLevelTable
        | StandardLevelSector
        | StandardLevelColumn
        | SpecialDate
        | RadioFrequencyArea
        | GroundTrafficControlService
        | AirTrafficControlService
        | SearchRescueService
        | InformationService
        | AirTrafficManagementService
        | PassengerService
        | FireFightingService
        | AirportSuppliesService
        | AirportClearanceService
        | AircraftGroundService
        | RadioCommunicationChannel
        | PilotControlledLighting
        | RulesProcedures
        | FlightRestriction
        | AirspaceBorderCrossing
        | RouteSegment
        | RouteDme
        | Route
        | ChangeOverPoint
        | DepartureLeg
        | ArrivalLeg
        | MissedApproachLeg
        | IntermediateLeg
        | InitialLeg
        | FinalLeg
        | ArrivalFeederLeg
        | ProcedureDme
        | StandardInstrumentDeparture
        | StandardInstrumentArrival
        | InstrumentApproachProcedure
        | NavigationAreaRestriction
        | SafeAltitudeArea
        | NavigationArea
        | CirclingArea
        | TerminalArrivalArea
        | Unit
        | OrganisationAuthority
        | VerticalStructure
        | ObstacleArea
        | AeronauticalGroundLight
        | SignificantPointInAirspace
        | DesignatedPoint
        | DistanceIndication
        | AngleIndication
        | SpecialNavigationSystem
        | SpecialNavigationStation
        | CheckpointVor
        | CheckpointIns
        | Vor
        | Tacan
        | Sdf
        | Ndb
        | MarkerBeacon
        | Localizer
        | Glidepath
        | Elevation
        | Dme
        | DirectionFinder
        | Azimuth
        | Navaid
        | UnplannedHolding
        | HoldingPattern
        | GeoBorder
        | AuthorityForAirspace
        | Airspace
        | TaxiwayElement
        | Taxiway
        | TaxiHoldingPosition
        | GuidanceLine
        | SeaplaneRampSite
        | SeaplaneLandingArea
        | MarkingBuoy
        | FloatingDockSite
        | RunwayVisualRange
        | RunwayElement
        | RunwayDirection
        | RunwayCentrelinePoint
        | RunwayBlastPad
        | Runway
        | ArrestingGear
        | TouchDownLiftOffMarking
        | TaxiwayMarking
        | TaxiHoldingPositionMarking
        | StandMarking
        | RunwayMarking
        | GuidanceLineMarking
        | DeicingAreaMarking
        | ApronMarking
        | AirportProtectionAreaMarking
        | VisualGlideSlopeIndicator
        | TouchDownLiftOffLightSystem
        | TaxiwayLightSystem
        | TaxiHoldingPositionLightSystem
        | RunwayProtectAreaLightSystem
        | RunwayDirectionLightSystem
        | GuidanceLineLightSystem
        | ApronLightSystem
        | ApproachLightingSystem
        | TouchDownLiftOff
        | Road
        | PassengerLoadingBridge
        | DeicingArea
        | ApronElement
        | Apron
        | AircraftStand
        | WorkArea
        | SurveyControlPoint
        | NonMovementArea
        | AltimeterSource
        | AirportHotSpot
        | RunwayProtectArea
        | TouchDownLiftOffSafeArea
        | AirportHeliportCollocation
        | AirportHeliport
        | AerialRefuelling
        | FeatureCollection
        | DirectedObservationAtDistance
        | DirectedObservation
        | Observation
        | RectifiedGridCoverage
        | GridCoverage
        | MultiSolidCoverage
        | MultiSurfaceCoverage
        | MultiCurveCoverage
        | MultiPointCoverage
        | DynamicFeatureCollection
        | DynamicFeature
        | RectifiedGrid
        | Grid
        | GeometricComplex
        | MultiSolid
        | MultiSurface
        | MultiCurve
        | MultiPoint
        | MultiGeometry
        | CompositeSolid
        | Solid
        | CompositeSurface
        | Shell
        | OrientableSurface
        | ElevatedSurface
        | Surface2
        | Tin
        | TriangulatedSurface
        | PolyhedralSurface
        | Surface1
        | Polygon
        | CompositeCurve
        | OrientableCurve
        | ElevatedCurve
        | Curve2
        | Curve1
        | Ring
        | LinearRing
        | LineString
        | ElevatedPoint
        | Point2
        | Point1
        | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "AIXMBasicMessage",
                    "type": AixmbasicMessage,
                    "namespace": "http://www.aixm.aero/schema/5.1.1/message",
                },
                {
                    "name": "RadarSystem",
                    "type": RadarSystem,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "SecondarySurveillanceRadar",
                    "type": SecondarySurveillanceRadar,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "PrimarySurveillanceRadar",
                    "type": PrimarySurveillanceRadar,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "PrecisionApproachRadar",
                    "type": PrecisionApproachRadar,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "HoldingAssessment",
                    "type": HoldingAssessment,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "StandardLevelTable",
                    "type": StandardLevelTable,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "StandardLevelSector",
                    "type": StandardLevelSector,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "StandardLevelColumn",
                    "type": StandardLevelColumn,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "SpecialDate",
                    "type": SpecialDate,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "RadioFrequencyArea",
                    "type": RadioFrequencyArea,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "GroundTrafficControlService",
                    "type": GroundTrafficControlService,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "AirTrafficControlService",
                    "type": AirTrafficControlService,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "SearchRescueService",
                    "type": SearchRescueService,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "InformationService",
                    "type": InformationService,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "AirTrafficManagementService",
                    "type": AirTrafficManagementService,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "PassengerService",
                    "type": PassengerService,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "FireFightingService",
                    "type": FireFightingService,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "AirportSuppliesService",
                    "type": AirportSuppliesService,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "AirportClearanceService",
                    "type": AirportClearanceService,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "AircraftGroundService",
                    "type": AircraftGroundService,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "RadioCommunicationChannel",
                    "type": RadioCommunicationChannel,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "PilotControlledLighting",
                    "type": PilotControlledLighting,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "RulesProcedures",
                    "type": RulesProcedures,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "FlightRestriction",
                    "type": FlightRestriction,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "AirspaceBorderCrossing",
                    "type": AirspaceBorderCrossing,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "RouteSegment",
                    "type": RouteSegment,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "RouteDME",
                    "type": RouteDme,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "Route",
                    "type": Route,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "ChangeOverPoint",
                    "type": ChangeOverPoint,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "DepartureLeg",
                    "type": DepartureLeg,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "ArrivalLeg",
                    "type": ArrivalLeg,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "MissedApproachLeg",
                    "type": MissedApproachLeg,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "IntermediateLeg",
                    "type": IntermediateLeg,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "InitialLeg",
                    "type": InitialLeg,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "FinalLeg",
                    "type": FinalLeg,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "ArrivalFeederLeg",
                    "type": ArrivalFeederLeg,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "ProcedureDME",
                    "type": ProcedureDme,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "StandardInstrumentDeparture",
                    "type": StandardInstrumentDeparture,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "StandardInstrumentArrival",
                    "type": StandardInstrumentArrival,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "InstrumentApproachProcedure",
                    "type": InstrumentApproachProcedure,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "NavigationAreaRestriction",
                    "type": NavigationAreaRestriction,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "SafeAltitudeArea",
                    "type": SafeAltitudeArea,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "NavigationArea",
                    "type": NavigationArea,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "CirclingArea",
                    "type": CirclingArea,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "TerminalArrivalArea",
                    "type": TerminalArrivalArea,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "Unit",
                    "type": Unit,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "OrganisationAuthority",
                    "type": OrganisationAuthority,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "VerticalStructure",
                    "type": VerticalStructure,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "ObstacleArea",
                    "type": ObstacleArea,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "AeronauticalGroundLight",
                    "type": AeronauticalGroundLight,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "SignificantPointInAirspace",
                    "type": SignificantPointInAirspace,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "DesignatedPoint",
                    "type": DesignatedPoint,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "DistanceIndication",
                    "type": DistanceIndication,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "AngleIndication",
                    "type": AngleIndication,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "SpecialNavigationSystem",
                    "type": SpecialNavigationSystem,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "SpecialNavigationStation",
                    "type": SpecialNavigationStation,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "CheckpointVOR",
                    "type": CheckpointVor,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "CheckpointINS",
                    "type": CheckpointIns,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "VOR",
                    "type": Vor,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "TACAN",
                    "type": Tacan,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "SDF",
                    "type": Sdf,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "NDB",
                    "type": Ndb,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "MarkerBeacon",
                    "type": MarkerBeacon,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "Localizer",
                    "type": Localizer,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "Glidepath",
                    "type": Glidepath,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "Elevation",
                    "type": Elevation,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "DME",
                    "type": Dme,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "DirectionFinder",
                    "type": DirectionFinder,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "Azimuth",
                    "type": Azimuth,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "Navaid",
                    "type": Navaid,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "UnplannedHolding",
                    "type": UnplannedHolding,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "HoldingPattern",
                    "type": HoldingPattern,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "GeoBorder",
                    "type": GeoBorder,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "AuthorityForAirspace",
                    "type": AuthorityForAirspace,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "Airspace",
                    "type": Airspace,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "TaxiwayElement",
                    "type": TaxiwayElement,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "Taxiway",
                    "type": Taxiway,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "TaxiHoldingPosition",
                    "type": TaxiHoldingPosition,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "GuidanceLine",
                    "type": GuidanceLine,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "SeaplaneRampSite",
                    "type": SeaplaneRampSite,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "SeaplaneLandingArea",
                    "type": SeaplaneLandingArea,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "MarkingBuoy",
                    "type": MarkingBuoy,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "FloatingDockSite",
                    "type": FloatingDockSite,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "RunwayVisualRange",
                    "type": RunwayVisualRange,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "RunwayElement",
                    "type": RunwayElement,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "RunwayDirection",
                    "type": RunwayDirection,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "RunwayCentrelinePoint",
                    "type": RunwayCentrelinePoint,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "RunwayBlastPad",
                    "type": RunwayBlastPad,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "Runway",
                    "type": Runway,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "ArrestingGear",
                    "type": ArrestingGear,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "TouchDownLiftOffMarking",
                    "type": TouchDownLiftOffMarking,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "TaxiwayMarking",
                    "type": TaxiwayMarking,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "TaxiHoldingPositionMarking",
                    "type": TaxiHoldingPositionMarking,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "StandMarking",
                    "type": StandMarking,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "RunwayMarking",
                    "type": RunwayMarking,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "GuidanceLineMarking",
                    "type": GuidanceLineMarking,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "DeicingAreaMarking",
                    "type": DeicingAreaMarking,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "ApronMarking",
                    "type": ApronMarking,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "AirportProtectionAreaMarking",
                    "type": AirportProtectionAreaMarking,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "VisualGlideSlopeIndicator",
                    "type": VisualGlideSlopeIndicator,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "TouchDownLiftOffLightSystem",
                    "type": TouchDownLiftOffLightSystem,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "TaxiwayLightSystem",
                    "type": TaxiwayLightSystem,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "TaxiHoldingPositionLightSystem",
                    "type": TaxiHoldingPositionLightSystem,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "RunwayProtectAreaLightSystem",
                    "type": RunwayProtectAreaLightSystem,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "RunwayDirectionLightSystem",
                    "type": RunwayDirectionLightSystem,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "GuidanceLineLightSystem",
                    "type": GuidanceLineLightSystem,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "ApronLightSystem",
                    "type": ApronLightSystem,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "ApproachLightingSystem",
                    "type": ApproachLightingSystem,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "TouchDownLiftOff",
                    "type": TouchDownLiftOff,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "Road",
                    "type": Road,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "PassengerLoadingBridge",
                    "type": PassengerLoadingBridge,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "DeicingArea",
                    "type": DeicingArea,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "ApronElement",
                    "type": ApronElement,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "Apron",
                    "type": Apron,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "AircraftStand",
                    "type": AircraftStand,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "WorkArea",
                    "type": WorkArea,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "SurveyControlPoint",
                    "type": SurveyControlPoint,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "NonMovementArea",
                    "type": NonMovementArea,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "AltimeterSource",
                    "type": AltimeterSource,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "AirportHotSpot",
                    "type": AirportHotSpot,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "RunwayProtectArea",
                    "type": RunwayProtectArea,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "TouchDownLiftOffSafeArea",
                    "type": TouchDownLiftOffSafeArea,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "AirportHeliportCollocation",
                    "type": AirportHeliportCollocation,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "AirportHeliport",
                    "type": AirportHeliport,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "AerialRefuelling",
                    "type": AerialRefuelling,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "FeatureCollection",
                    "type": FeatureCollection,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "DirectedObservationAtDistance",
                    "type": DirectedObservationAtDistance,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "DirectedObservation",
                    "type": DirectedObservation,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "Observation",
                    "type": Observation,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "RectifiedGridCoverage",
                    "type": RectifiedGridCoverage,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "GridCoverage",
                    "type": GridCoverage,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "MultiSolidCoverage",
                    "type": MultiSolidCoverage,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "MultiSurfaceCoverage",
                    "type": MultiSurfaceCoverage,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "MultiCurveCoverage",
                    "type": MultiCurveCoverage,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "MultiPointCoverage",
                    "type": MultiPointCoverage,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "DynamicFeatureCollection",
                    "type": DynamicFeatureCollection,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "DynamicFeature",
                    "type": DynamicFeature,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "RectifiedGrid",
                    "type": RectifiedGrid,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "Grid",
                    "type": Grid,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "GeometricComplex",
                    "type": GeometricComplex,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "MultiSolid",
                    "type": MultiSolid,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "MultiSurface",
                    "type": MultiSurface,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "MultiCurve",
                    "type": MultiCurve,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "MultiPoint",
                    "type": MultiPoint,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "MultiGeometry",
                    "type": MultiGeometry,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "CompositeSolid",
                    "type": CompositeSolid,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "Solid",
                    "type": Solid,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "CompositeSurface",
                    "type": CompositeSurface,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "Shell",
                    "type": Shell,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "OrientableSurface",
                    "type": OrientableSurface,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "ElevatedSurface",
                    "type": ElevatedSurface,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "Surface",
                    "type": Surface2,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "Tin",
                    "type": Tin,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "TriangulatedSurface",
                    "type": TriangulatedSurface,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "PolyhedralSurface",
                    "type": PolyhedralSurface,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "Surface",
                    "type": Surface1,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "Polygon",
                    "type": Polygon,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "CompositeCurve",
                    "type": CompositeCurve,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "OrientableCurve",
                    "type": OrientableCurve,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "ElevatedCurve",
                    "type": ElevatedCurve,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "Curve",
                    "type": Curve2,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "Curve",
                    "type": Curve1,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "Ring",
                    "type": Ring,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "LinearRing",
                    "type": LinearRing,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "LineString",
                    "type": LineString,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "ElevatedPoint",
                    "type": ElevatedPoint,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "Point",
                    "type": Point2,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "Point",
                    "type": Point1,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
            ),
        },
    )
    owns: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
    type_value: TypeType = field(
        init=False,
        default=TypeType.SIMPLE,
        metadata={
            "name": "type",
            "type": "Attribute",
            "namespace": "http://www.w3.org/1999/xlink",
        },
    )
    href: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://www.w3.org/1999/xlink",
        },
    )
    role: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://www.w3.org/1999/xlink",
            "min_length": 1,
        },
    )
    arcrole: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://www.w3.org/1999/xlink",
            "min_length": 1,
        },
    )
    title: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://www.w3.org/1999/xlink",
        },
    )
    show: ShowType | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://www.w3.org/1999/xlink",
        },
    )
    actuate: ActuateType | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://www.w3.org/1999/xlink",
        },
    )
    nil_reason: str | NilReasonEnumerationValue | None = field(
        default=None,
        metadata={
            "name": "nilReason",
            "type": "Attribute",
            "pattern": r"other:\w{2,}",
        },
    )
    remote_schema: str | None = field(
        default=None,
        metadata={
            "name": "remoteSchema",
            "type": "Attribute",
            "namespace": "http://www.opengis.net/gml/3.2",
        },
    )


@dataclass(kw_only=True)
class Subject(TargetPropertyType):
    class Meta:
        name = "subject"
        namespace = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class Target(TargetPropertyType):
    class Meta:
        name = "target"
        namespace = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class Using(ProcedurePropertyType1):
    class Meta:
        name = "using"
        namespace = "http://www.opengis.net/gml/3.2"
