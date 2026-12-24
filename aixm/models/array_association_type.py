from __future__ import annotations

from dataclasses import dataclass, field
from typing import ForwardRef

from aixm.models.abstract_general_operation_parameter_property_type import (
    OperationParameterGroup,
)
from aixm.models.abstract_general_parameter_value_property_type import (
    ParameterValueGroup,
)
from aixm.models.abstract_gmltype import AbstractGmltype
from aixm.models.abstract_time_primitive_type import (
    TimeEdge,
    TimeInstant,
    TimeNode,
    TimePeriod,
)
from aixm.models.aerial_refuelling import AerialRefuelling
from aixm.models.aerial_refuelling_time_slice import AerialRefuellingTimeSlice
from aixm.models.aeronautical_ground_light import AeronauticalGroundLight
from aixm.models.aeronautical_ground_light_time_slice import (
    AeronauticalGroundLightTimeSlice,
)
from aixm.models.affine_cs_1 import AffineCs1
from aixm.models.affine_placement import AffinePlacement
from aixm.models.air_traffic_control_service import AirTrafficControlService
from aixm.models.air_traffic_control_service_time_slice import (
    AirTrafficControlServiceTimeSlice,
)
from aixm.models.air_traffic_management_service import (
    AirTrafficManagementService,
)
from aixm.models.air_traffic_management_service_time_slice import (
    AirTrafficManagementServiceTimeSlice,
)
from aixm.models.aircraft_ground_service import AircraftGroundService
from aixm.models.aircraft_ground_service_time_slice import (
    AircraftGroundServiceTimeSlice,
)
from aixm.models.aircraft_stand import AircraftStand
from aixm.models.aircraft_stand_time_slice import AircraftStandTimeSlice
from aixm.models.airport_clearance_service import AirportClearanceService
from aixm.models.airport_clearance_service_time_slice import (
    AirportClearanceServiceTimeSlice,
)
from aixm.models.airport_heliport import AirportHeliport
from aixm.models.airport_heliport_collocation import AirportHeliportCollocation
from aixm.models.airport_heliport_collocation_time_slice import (
    AirportHeliportCollocationTimeSlice,
)
from aixm.models.airport_heliport_time_slice import AirportHeliportTimeSlice
from aixm.models.airport_hot_spot import AirportHotSpot
from aixm.models.airport_hot_spot_time_slice import AirportHotSpotTimeSlice
from aixm.models.airport_protection_area_marking import (
    AirportProtectionAreaMarking,
)
from aixm.models.airport_protection_area_marking_time_slice import (
    AirportProtectionAreaMarkingTimeSlice,
)
from aixm.models.airport_supplies_service import AirportSuppliesService
from aixm.models.airport_supplies_service_time_slice import (
    AirportSuppliesServiceTimeSlice,
)
from aixm.models.airspace import Airspace
from aixm.models.airspace_border_crossing import AirspaceBorderCrossing
from aixm.models.airspace_border_crossing_time_slice import (
    AirspaceBorderCrossingTimeSlice,
)
from aixm.models.airspace_time_slice import AirspaceTimeSlice
from aixm.models.aixmbasic_message import AixmbasicMessage
from aixm.models.altimeter_source import AltimeterSource
from aixm.models.altimeter_source_time_slice import AltimeterSourceTimeSlice
from aixm.models.angle_indication import AngleIndication
from aixm.models.angle_indication_time_slice import AngleIndicationTimeSlice
from aixm.models.approach_lighting_system import ApproachLightingSystem
from aixm.models.approach_lighting_system_time_slice import (
    ApproachLightingSystemTimeSlice,
)
from aixm.models.apron import Apron
from aixm.models.apron_element import ApronElement
from aixm.models.apron_element_time_slice import ApronElementTimeSlice
from aixm.models.apron_light_system import ApronLightSystem
from aixm.models.apron_light_system_time_slice import ApronLightSystemTimeSlice
from aixm.models.apron_marking import ApronMarking
from aixm.models.apron_marking_time_slice import ApronMarkingTimeSlice
from aixm.models.apron_time_slice import ApronTimeSlice
from aixm.models.arc import Arc
from aixm.models.arc_by_bulge import ArcByBulge
from aixm.models.arc_by_center_point import ArcByCenterPoint
from aixm.models.arc_string import ArcString
from aixm.models.arc_string_by_bulge import ArcStringByBulge
from aixm.models.arresting_gear import ArrestingGear
from aixm.models.arresting_gear_time_slice import ArrestingGearTimeSlice
from aixm.models.arrival_feeder_leg import ArrivalFeederLeg
from aixm.models.arrival_feeder_leg_time_slice import ArrivalFeederLegTimeSlice
from aixm.models.arrival_leg import ArrivalLeg
from aixm.models.arrival_leg_time_slice import ArrivalLegTimeSlice
from aixm.models.authority_for_airspace import AuthorityForAirspace
from aixm.models.authority_for_airspace_time_slice import (
    AuthorityForAirspaceTimeSlice,
)
from aixm.models.azimuth import Azimuth
from aixm.models.azimuth_time_slice import AzimuthTimeSlice
from aixm.models.base_unit import BaseUnit
from aixm.models.bezier import Bezier
from aixm.models.boolean_1 import Boolean1
from aixm.models.boolean_list import BooleanList
from aixm.models.bspline import Bspline
from aixm.models.cartesian_cs_1 import CartesianCs1
from aixm.models.category import Category
from aixm.models.category_extent import CategoryExtent
from aixm.models.category_list import CategoryList
from aixm.models.change_over_point import ChangeOverPoint
from aixm.models.change_over_point_time_slice import ChangeOverPointTimeSlice
from aixm.models.checkpoint_ins import CheckpointIns
from aixm.models.checkpoint_instime_slice import CheckpointInstimeSlice
from aixm.models.checkpoint_vor import CheckpointVor
from aixm.models.checkpoint_vortime_slice import CheckpointVortimeSlice
from aixm.models.circle import Circle
from aixm.models.circle_by_center_point import CircleByCenterPoint
from aixm.models.circling_area import CirclingArea
from aixm.models.circling_area_time_slice import CirclingAreaTimeSlice
from aixm.models.clothoid import Clothoid
from aixm.models.conventional_unit import ConventionalUnit
from aixm.models.coordinate_operation_property_type import (
    ConcatenatedOperation,
    PassThroughOperation,
)
from aixm.models.coordinate_system_axis import CoordinateSystemAxis
from aixm.models.count import Count
from aixm.models.count_extent import CountExtent
from aixm.models.count_list import CountList
from aixm.models.coverage_function import CoverageFunction
from aixm.models.coverage_mapping_rule import CoverageMappingRule
from aixm.models.cubic_spline import CubicSpline
from aixm.models.curve_property_type_1 import (
    CompositeCurve,
    Curve1,
    Curve2,
    ElevatedCurve,
    OffsetCurve,
    OrientableCurve,
    Ring,
)
from aixm.models.cylindrical_cs_1 import CylindricalCs1
from aixm.models.data_block import DataBlock
from aixm.models.definition import Definition
from aixm.models.definition_proxy import DefinitionProxy
from aixm.models.deicing_area import DeicingArea
from aixm.models.deicing_area_marking import DeicingAreaMarking
from aixm.models.deicing_area_marking_time_slice import (
    DeicingAreaMarkingTimeSlice,
)
from aixm.models.deicing_area_time_slice import DeicingAreaTimeSlice
from aixm.models.departure_leg import DepartureLeg
from aixm.models.departure_leg_time_slice import DepartureLegTimeSlice
from aixm.models.derived_unit import DerivedUnit
from aixm.models.designated_point import DesignatedPoint
from aixm.models.designated_point_time_slice import DesignatedPointTimeSlice
from aixm.models.dictionary_type import (
    DefinitionCollection,
    Dictionary,
)
from aixm.models.direction_finder import DirectionFinder
from aixm.models.direction_finder_time_slice import DirectionFinderTimeSlice
from aixm.models.distance_indication import DistanceIndication
from aixm.models.distance_indication_time_slice import (
    DistanceIndicationTimeSlice,
)
from aixm.models.dme import Dme
from aixm.models.dmetime_slice import DmetimeSlice
from aixm.models.dynamic_feature import DynamicFeature
from aixm.models.dynamic_feature_collection_type import (
    DynamicFeatureCollection,
)
from aixm.models.elevated_point import ElevatedPoint
from aixm.models.elevated_surface import ElevatedSurface
from aixm.models.elevation import Elevation
from aixm.models.elevation_time_slice import ElevationTimeSlice
from aixm.models.ellipsoid_1 import Ellipsoid1
from aixm.models.ellipsoidal_cs_1 import EllipsoidalCs1
from aixm.models.envelope import Envelope
from aixm.models.envelope_with_time_period import EnvelopeWithTimePeriod
from aixm.models.face_or_topo_solid_property_type import (
    Edge,
    Face,
    Node,
    TopoSolid,
)
from aixm.models.feature_property_type import (
    DirectedObservation,
    DirectedObservationAtDistance,
    FeatureCollection,
    Observation,
)
from aixm.models.file import File
from aixm.models.final_leg import FinalLeg
from aixm.models.final_leg_time_slice import FinalLegTimeSlice
from aixm.models.fire_fighting_service import FireFightingService
from aixm.models.fire_fighting_service_time_slice import (
    FireFightingServiceTimeSlice,
)
from aixm.models.flight_restriction import FlightRestriction
from aixm.models.flight_restriction_time_slice import (
    FlightRestrictionTimeSlice,
)
from aixm.models.floating_dock_site import FloatingDockSite
from aixm.models.floating_dock_site_time_slice import FloatingDockSiteTimeSlice
from aixm.models.generic_meta_data import GenericMetaData
from aixm.models.geo_border import GeoBorder
from aixm.models.geo_border_time_slice import GeoBorderTimeSlice
from aixm.models.geodesic import Geodesic
from aixm.models.geodesic_string import GeodesicString
from aixm.models.geometric_complex import GeometricComplex
from aixm.models.geometry_array_property_type import MultiGeometry
from aixm.models.glidepath import Glidepath
from aixm.models.glidepath_time_slice import GlidepathTimeSlice
from aixm.models.grid import Grid
from aixm.models.grid_coverage import GridCoverage
from aixm.models.grid_function import GridFunction
from aixm.models.ground_traffic_control_service import (
    GroundTrafficControlService,
)
from aixm.models.ground_traffic_control_service_time_slice import (
    GroundTrafficControlServiceTimeSlice,
)
from aixm.models.guidance_line import GuidanceLine
from aixm.models.guidance_line_light_system import GuidanceLineLightSystem
from aixm.models.guidance_line_light_system_time_slice import (
    GuidanceLineLightSystemTimeSlice,
)
from aixm.models.guidance_line_marking import GuidanceLineMarking
from aixm.models.guidance_line_marking_time_slice import (
    GuidanceLineMarkingTimeSlice,
)
from aixm.models.guidance_line_time_slice import GuidanceLineTimeSlice
from aixm.models.holding_assessment import HoldingAssessment
from aixm.models.holding_assessment_time_slice import (
    HoldingAssessmentTimeSlice,
)
from aixm.models.holding_pattern import HoldingPattern
from aixm.models.holding_pattern_time_slice import HoldingPatternTimeSlice
from aixm.models.information_service import InformationService
from aixm.models.information_service_time_slice import (
    InformationServiceTimeSlice,
)
from aixm.models.initial_leg import InitialLeg
from aixm.models.initial_leg_time_slice import InitialLegTimeSlice
from aixm.models.instrument_approach_procedure import (
    InstrumentApproachProcedure,
)
from aixm.models.instrument_approach_procedure_time_slice import (
    InstrumentApproachProcedureTimeSlice,
)
from aixm.models.intermediate_leg import IntermediateLeg
from aixm.models.intermediate_leg_time_slice import IntermediateLegTimeSlice
from aixm.models.line_string import LineString
from aixm.models.line_string_segment import LineStringSegment
from aixm.models.linear_cs_1 import LinearCs1
from aixm.models.linear_ring import LinearRing
from aixm.models.localizer import Localizer
from aixm.models.localizer_time_slice import LocalizerTimeSlice
from aixm.models.marker_beacon import MarkerBeacon
from aixm.models.marker_beacon_time_slice import MarkerBeaconTimeSlice
from aixm.models.marking_buoy import MarkingBuoy
from aixm.models.marking_buoy_time_slice import MarkingBuoyTimeSlice
from aixm.models.member import Member
from aixm.models.missed_approach_leg import MissedApproachLeg
from aixm.models.missed_approach_leg_time_slice import (
    MissedApproachLegTimeSlice,
)
from aixm.models.moving_object_status import MovingObjectStatus
from aixm.models.multi_curve import MultiCurve
from aixm.models.multi_curve_coverage import MultiCurveCoverage
from aixm.models.multi_point import MultiPoint
from aixm.models.multi_point_coverage import MultiPointCoverage
from aixm.models.multi_solid import MultiSolid
from aixm.models.multi_solid_coverage import MultiSolidCoverage
from aixm.models.multi_surface import MultiSurface
from aixm.models.multi_surface_coverage import MultiSurfaceCoverage
from aixm.models.navaid import Navaid
from aixm.models.navaid_time_slice import NavaidTimeSlice
from aixm.models.navigation_area import NavigationArea
from aixm.models.navigation_area_restriction import NavigationAreaRestriction
from aixm.models.navigation_area_restriction_time_slice import (
    NavigationAreaRestrictionTimeSlice,
)
from aixm.models.navigation_area_time_slice import NavigationAreaTimeSlice
from aixm.models.ndb import Ndb
from aixm.models.ndbtime_slice import NdbtimeSlice
from aixm.models.non_movement_area import NonMovementArea
from aixm.models.non_movement_area_time_slice import NonMovementAreaTimeSlice
from aixm.models.oblique_cartesian_cs import ObliqueCartesianCs
from aixm.models.obstacle_area import ObstacleArea
from aixm.models.obstacle_area_time_slice import ObstacleAreaTimeSlice
from aixm.models.operation_method import OperationMethod
from aixm.models.operation_parameter_1 import OperationParameter1
from aixm.models.organisation_authority import OrganisationAuthority
from aixm.models.organisation_authority_time_slice import (
    OrganisationAuthorityTimeSlice,
)
from aixm.models.parameter_value_1 import ParameterValue1
from aixm.models.passenger_loading_bridge import PassengerLoadingBridge
from aixm.models.passenger_loading_bridge_time_slice import (
    PassengerLoadingBridgeTimeSlice,
)
from aixm.models.passenger_service import PassengerService
from aixm.models.passenger_service_time_slice import PassengerServiceTimeSlice
from aixm.models.pilot_controlled_lighting import PilotControlledLighting
from aixm.models.pilot_controlled_lighting_time_slice import (
    PilotControlledLightingTimeSlice,
)
from aixm.models.point_1 import Point1
from aixm.models.point_2 import Point2
from aixm.models.polar_cs_1 import PolarCs1
from aixm.models.polygon import Polygon
from aixm.models.polyhedral_surface import PolyhedralSurface
from aixm.models.precision_approach_radar import PrecisionApproachRadar
from aixm.models.precision_approach_radar_time_slice import (
    PrecisionApproachRadarTimeSlice,
)
from aixm.models.primary_surveillance_radar import PrimarySurveillanceRadar
from aixm.models.primary_surveillance_radar_time_slice import (
    PrimarySurveillanceRadarTimeSlice,
)
from aixm.models.prime_meridian_1 import PrimeMeridian1
from aixm.models.procedure_dme import ProcedureDme
from aixm.models.procedure_dmetime_slice import ProcedureDmetimeSlice
from aixm.models.quantity import Quantity
from aixm.models.quantity_extent import QuantityExtent
from aixm.models.quantity_list import QuantityList
from aixm.models.radar_system import RadarSystem
from aixm.models.radar_system_time_slice import RadarSystemTimeSlice
from aixm.models.radio_communication_channel import RadioCommunicationChannel
from aixm.models.radio_communication_channel_time_slice import (
    RadioCommunicationChannelTimeSlice,
)
from aixm.models.radio_frequency_area import RadioFrequencyArea
from aixm.models.radio_frequency_area_time_slice import (
    RadioFrequencyAreaTimeSlice,
)
from aixm.models.rectified_grid import RectifiedGrid
from aixm.models.rectified_grid_coverage import RectifiedGridCoverage
from aixm.models.road import Road
from aixm.models.road_time_slice import RoadTimeSlice
from aixm.models.route import Route
from aixm.models.route_dme import RouteDme
from aixm.models.route_dmetime_slice import RouteDmetimeSlice
from aixm.models.route_segment import RouteSegment
from aixm.models.route_segment_time_slice import RouteSegmentTimeSlice
from aixm.models.route_time_slice import RouteTimeSlice
from aixm.models.rules_procedures import RulesProcedures
from aixm.models.rules_procedures_time_slice import RulesProceduresTimeSlice
from aixm.models.runway import Runway
from aixm.models.runway_blast_pad import RunwayBlastPad
from aixm.models.runway_blast_pad_time_slice import RunwayBlastPadTimeSlice
from aixm.models.runway_centreline_point import RunwayCentrelinePoint
from aixm.models.runway_centreline_point_time_slice import (
    RunwayCentrelinePointTimeSlice,
)
from aixm.models.runway_direction import RunwayDirection
from aixm.models.runway_direction_light_system import (
    RunwayDirectionLightSystem,
)
from aixm.models.runway_direction_light_system_time_slice import (
    RunwayDirectionLightSystemTimeSlice,
)
from aixm.models.runway_direction_time_slice import RunwayDirectionTimeSlice
from aixm.models.runway_element import RunwayElement
from aixm.models.runway_element_time_slice import RunwayElementTimeSlice
from aixm.models.runway_marking import RunwayMarking
from aixm.models.runway_marking_time_slice import RunwayMarkingTimeSlice
from aixm.models.runway_protect_area import RunwayProtectArea
from aixm.models.runway_protect_area_light_system import (
    RunwayProtectAreaLightSystem,
)
from aixm.models.runway_protect_area_light_system_time_slice import (
    RunwayProtectAreaLightSystemTimeSlice,
)
from aixm.models.runway_protect_area_time_slice import (
    RunwayProtectAreaTimeSlice,
)
from aixm.models.runway_time_slice import RunwayTimeSlice
from aixm.models.runway_visual_range import RunwayVisualRange
from aixm.models.runway_visual_range_time_slice import (
    RunwayVisualRangeTimeSlice,
)
from aixm.models.safe_altitude_area import SafeAltitudeArea
from aixm.models.safe_altitude_area_time_slice import SafeAltitudeAreaTimeSlice
from aixm.models.sc_crs_property_type import (
    CompoundCrs,
    Conversion1,
    DerivedCrs,
    EngineeringCrs,
    EngineeringDatum1,
    GeocentricCrs,
    GeodeticCrs,
    GeodeticDatum1,
    GeographicCrs,
    ImageCrs,
    ImageDatum1,
    ProjectedCrs,
    TemporalCrs,
    TemporalDatum1,
    VerticalCrs,
    VerticalDatum1,
)
from aixm.models.sdf import Sdf
from aixm.models.sdftime_slice import SdftimeSlice
from aixm.models.seaplane_landing_area import SeaplaneLandingArea
from aixm.models.seaplane_landing_area_time_slice import (
    SeaplaneLandingAreaTimeSlice,
)
from aixm.models.seaplane_ramp_site import SeaplaneRampSite
from aixm.models.seaplane_ramp_site_time_slice import SeaplaneRampSiteTimeSlice
from aixm.models.search_rescue_service import SearchRescueService
from aixm.models.search_rescue_service_time_slice import (
    SearchRescueServiceTimeSlice,
)
from aixm.models.secondary_surveillance_radar import SecondarySurveillanceRadar
from aixm.models.secondary_surveillance_radar_time_slice import (
    SecondarySurveillanceRadarTimeSlice,
)
from aixm.models.significant_point_in_airspace import (
    SignificantPointInAirspace,
)
from aixm.models.significant_point_in_airspace_time_slice import (
    SignificantPointInAirspaceTimeSlice,
)
from aixm.models.solid import Solid
from aixm.models.solid_property_type import CompositeSolid
from aixm.models.special_date import SpecialDate
from aixm.models.special_date_time_slice import SpecialDateTimeSlice
from aixm.models.special_navigation_station import SpecialNavigationStation
from aixm.models.special_navigation_station_time_slice import (
    SpecialNavigationStationTimeSlice,
)
from aixm.models.special_navigation_system import SpecialNavigationSystem
from aixm.models.special_navigation_system_time_slice import (
    SpecialNavigationSystemTimeSlice,
)
from aixm.models.spherical_cs_1 import SphericalCs1
from aixm.models.stand_marking import StandMarking
from aixm.models.stand_marking_time_slice import StandMarkingTimeSlice
from aixm.models.standard_instrument_arrival import StandardInstrumentArrival
from aixm.models.standard_instrument_arrival_time_slice import (
    StandardInstrumentArrivalTimeSlice,
)
from aixm.models.standard_instrument_departure import (
    StandardInstrumentDeparture,
)
from aixm.models.standard_instrument_departure_time_slice import (
    StandardInstrumentDepartureTimeSlice,
)
from aixm.models.standard_level_column import StandardLevelColumn
from aixm.models.standard_level_column_time_slice import (
    StandardLevelColumnTimeSlice,
)
from aixm.models.standard_level_sector import StandardLevelSector
from aixm.models.standard_level_sector_time_slice import (
    StandardLevelSectorTimeSlice,
)
from aixm.models.standard_level_table import StandardLevelTable
from aixm.models.standard_level_table_time_slice import (
    StandardLevelTableTimeSlice,
)
from aixm.models.surface_1 import Surface1
from aixm.models.surface_2 import Surface2
from aixm.models.surface_property_type_1 import (
    CompositeSurface,
    OrientableSurface,
    Shell,
)
from aixm.models.survey_control_point import SurveyControlPoint
from aixm.models.survey_control_point_time_slice import (
    SurveyControlPointTimeSlice,
)
from aixm.models.tacan import Tacan
from aixm.models.tacantime_slice import TacantimeSlice
from aixm.models.taxi_holding_position import TaxiHoldingPosition
from aixm.models.taxi_holding_position_light_system import (
    TaxiHoldingPositionLightSystem,
)
from aixm.models.taxi_holding_position_light_system_time_slice import (
    TaxiHoldingPositionLightSystemTimeSlice,
)
from aixm.models.taxi_holding_position_marking import (
    TaxiHoldingPositionMarking,
)
from aixm.models.taxi_holding_position_marking_time_slice import (
    TaxiHoldingPositionMarkingTimeSlice,
)
from aixm.models.taxi_holding_position_time_slice import (
    TaxiHoldingPositionTimeSlice,
)
from aixm.models.taxiway import Taxiway
from aixm.models.taxiway_element import TaxiwayElement
from aixm.models.taxiway_element_time_slice import TaxiwayElementTimeSlice
from aixm.models.taxiway_light_system import TaxiwayLightSystem
from aixm.models.taxiway_light_system_time_slice import (
    TaxiwayLightSystemTimeSlice,
)
from aixm.models.taxiway_marking import TaxiwayMarking
from aixm.models.taxiway_marking_time_slice import TaxiwayMarkingTimeSlice
from aixm.models.taxiway_time_slice import TaxiwayTimeSlice
from aixm.models.temporal_cs import TemporalCs
from aixm.models.terminal_arrival_area import TerminalArrivalArea
from aixm.models.terminal_arrival_area_time_slice import (
    TerminalArrivalAreaTimeSlice,
)
from aixm.models.time_calendar import TimeCalendar
from aixm.models.time_clock import TimeClock
from aixm.models.time_coordinate_system import TimeCoordinateSystem
from aixm.models.time_cs_1 import TimeCs1
from aixm.models.time_ordinal_reference_system import (
    TimeOrdinalReferenceSystem,
)
from aixm.models.time_reference_system import TimeReferenceSystem
from aixm.models.time_topology_complex import TimeTopologyComplex
from aixm.models.tin import Tin
from aixm.models.topo_complex_type import TopoComplex
from aixm.models.touch_down_lift_off import TouchDownLiftOff
from aixm.models.touch_down_lift_off_light_system import (
    TouchDownLiftOffLightSystem,
)
from aixm.models.touch_down_lift_off_light_system_time_slice import (
    TouchDownLiftOffLightSystemTimeSlice,
)
from aixm.models.touch_down_lift_off_marking import TouchDownLiftOffMarking
from aixm.models.touch_down_lift_off_marking_time_slice import (
    TouchDownLiftOffMarkingTimeSlice,
)
from aixm.models.touch_down_lift_off_safe_area import TouchDownLiftOffSafeArea
from aixm.models.touch_down_lift_off_safe_area_time_slice import (
    TouchDownLiftOffSafeAreaTimeSlice,
)
from aixm.models.touch_down_lift_off_time_slice import (
    TouchDownLiftOffTimeSlice,
)
from aixm.models.transformation import Transformation
from aixm.models.triangulated_surface import TriangulatedSurface
from aixm.models.unit import Unit
from aixm.models.unit_definition import UnitDefinition
from aixm.models.unit_time_slice import UnitTimeSlice
from aixm.models.unplanned_holding import UnplannedHolding
from aixm.models.unplanned_holding_time_slice import UnplannedHoldingTimeSlice
from aixm.models.user_defined_cs_1 import UserDefinedCs1
from aixm.models.value_array_property_type import (
    CompositeValue,
    ValueArray,
)
from aixm.models.vertical_cs_1 import VerticalCs1
from aixm.models.vertical_structure import VerticalStructure
from aixm.models.vertical_structure_time_slice import (
    VerticalStructureTimeSlice,
)
from aixm.models.visual_glide_slope_indicator import VisualGlideSlopeIndicator
from aixm.models.visual_glide_slope_indicator_time_slice import (
    VisualGlideSlopeIndicatorTimeSlice,
)
from aixm.models.vor import Vor
from aixm.models.vortime_slice import VortimeSlice
from aixm.models.work_area import WorkArea
from aixm.models.work_area_time_slice import WorkAreaTimeSlice

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class ArrayAssociationType:
    choice: list[
        GenericMetaData
        | ParameterValueGroup
        | ParameterValue1
        | GridFunction
        | CoverageMappingRule
        | CoverageFunction
        | File
        | DataBlock
        | QuantityExtent
        | CountExtent
        | CategoryExtent
        | ValueArray
        | CompositeValue
        | QuantityList
        | CountList
        | CategoryList
        | BooleanList
        | Quantity
        | Count
        | Category
        | Boolean1
        | AffinePlacement
        | Geodesic
        | GeodesicString
        | Clothoid
        | OffsetCurve
        | Bezier
        | Bspline
        | CubicSpline
        | CircleByCenterPoint
        | ArcByCenterPoint
        | ArcByBulge
        | ArcStringByBulge
        | Circle
        | Arc
        | ArcString
        | LineStringSegment
        | EnvelopeWithTimePeriod
        | Envelope
        | Array
        | Bag
        | TopoComplex
        | TopoSolid
        | Face
        | Edge
        | Node
        | SecondarySurveillanceRadarTimeSlice
        | RadarSystemTimeSlice
        | PrimarySurveillanceRadarTimeSlice
        | PrecisionApproachRadarTimeSlice
        | HoldingAssessmentTimeSlice
        | StandardLevelTableTimeSlice
        | StandardLevelSectorTimeSlice
        | StandardLevelColumnTimeSlice
        | SpecialDateTimeSlice
        | RadioFrequencyAreaTimeSlice
        | SearchRescueServiceTimeSlice
        | RadioCommunicationChannelTimeSlice
        | PilotControlledLightingTimeSlice
        | PassengerServiceTimeSlice
        | InformationServiceTimeSlice
        | GroundTrafficControlServiceTimeSlice
        | FireFightingServiceTimeSlice
        | AirTrafficManagementServiceTimeSlice
        | AirTrafficControlServiceTimeSlice
        | AirportSuppliesServiceTimeSlice
        | AirportClearanceServiceTimeSlice
        | AircraftGroundServiceTimeSlice
        | RulesProceduresTimeSlice
        | FlightRestrictionTimeSlice
        | AirspaceBorderCrossingTimeSlice
        | RouteSegmentTimeSlice
        | RouteDmetimeSlice
        | RouteTimeSlice
        | ChangeOverPointTimeSlice
        | ProcedureDmetimeSlice
        | NavigationAreaRestrictionTimeSlice
        | MissedApproachLegTimeSlice
        | IntermediateLegTimeSlice
        | InitialLegTimeSlice
        | FinalLegTimeSlice
        | DepartureLegTimeSlice
        | ArrivalLegTimeSlice
        | ArrivalFeederLegTimeSlice
        | SafeAltitudeAreaTimeSlice
        | StandardInstrumentDepartureTimeSlice
        | NavigationAreaTimeSlice
        | StandardInstrumentArrivalTimeSlice
        | CirclingAreaTimeSlice
        | TerminalArrivalAreaTimeSlice
        | InstrumentApproachProcedureTimeSlice
        | UnitTimeSlice
        | OrganisationAuthorityTimeSlice
        | VerticalStructureTimeSlice
        | ObstacleAreaTimeSlice
        | AeronauticalGroundLightTimeSlice
        | SignificantPointInAirspaceTimeSlice
        | DesignatedPointTimeSlice
        | DistanceIndicationTimeSlice
        | AngleIndicationTimeSlice
        | VortimeSlice
        | TacantimeSlice
        | SpecialNavigationSystemTimeSlice
        | SpecialNavigationStationTimeSlice
        | SdftimeSlice
        | NdbtimeSlice
        | NavaidTimeSlice
        | MarkerBeaconTimeSlice
        | LocalizerTimeSlice
        | GlidepathTimeSlice
        | ElevationTimeSlice
        | DmetimeSlice
        | DirectionFinderTimeSlice
        | CheckpointVortimeSlice
        | CheckpointInstimeSlice
        | AzimuthTimeSlice
        | UnplannedHoldingTimeSlice
        | HoldingPatternTimeSlice
        | GeoBorderTimeSlice
        | AuthorityForAirspaceTimeSlice
        | AirspaceTimeSlice
        | TaxiwayElementTimeSlice
        | TaxiwayTimeSlice
        | TaxiHoldingPositionTimeSlice
        | GuidanceLineTimeSlice
        | SeaplaneRampSiteTimeSlice
        | SeaplaneLandingAreaTimeSlice
        | MarkingBuoyTimeSlice
        | FloatingDockSiteTimeSlice
        | VisualGlideSlopeIndicatorTimeSlice
        | RunwayVisualRangeTimeSlice
        | RunwayProtectAreaTimeSlice
        | RunwayElementTimeSlice
        | RunwayDirectionTimeSlice
        | RunwayCentrelinePointTimeSlice
        | RunwayBlastPadTimeSlice
        | RunwayTimeSlice
        | ArrestingGearTimeSlice
        | TouchDownLiftOffMarkingTimeSlice
        | TaxiwayMarkingTimeSlice
        | TaxiHoldingPositionMarkingTimeSlice
        | StandMarkingTimeSlice
        | RunwayMarkingTimeSlice
        | GuidanceLineMarkingTimeSlice
        | DeicingAreaMarkingTimeSlice
        | ApronMarkingTimeSlice
        | AirportProtectionAreaMarkingTimeSlice
        | TouchDownLiftOffLightSystemTimeSlice
        | TaxiwayLightSystemTimeSlice
        | TaxiHoldingPositionLightSystemTimeSlice
        | RunwayProtectAreaLightSystemTimeSlice
        | RunwayDirectionLightSystemTimeSlice
        | GuidanceLineLightSystemTimeSlice
        | ApronLightSystemTimeSlice
        | ApproachLightingSystemTimeSlice
        | TouchDownLiftOffSafeAreaTimeSlice
        | TouchDownLiftOffTimeSlice
        | RoadTimeSlice
        | PassengerLoadingBridgeTimeSlice
        | DeicingAreaTimeSlice
        | ApronElementTimeSlice
        | ApronTimeSlice
        | AircraftStandTimeSlice
        | WorkAreaTimeSlice
        | SurveyControlPointTimeSlice
        | NonMovementAreaTimeSlice
        | AltimeterSourceTimeSlice
        | AirportHotSpotTimeSlice
        | AirportHeliportCollocationTimeSlice
        | AirportHeliportTimeSlice
        | AerialRefuellingTimeSlice
        | MovingObjectStatus
        | AixmbasicMessage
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
        | TimeTopologyComplex
        | TimeEdge
        | TimeNode
        | TimePeriod
        | TimeInstant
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
        | DefinitionProxy
        | DefinitionCollection
        | TimeOrdinalReferenceSystem
        | TimeClock
        | TimeCalendar
        | TimeCoordinateSystem
        | TimeReferenceSystem
        | OperationParameterGroup
        | OperationParameter1
        | OperationMethod
        | ConcatenatedOperation
        | Transformation
        | Conversion1
        | PassThroughOperation
        | PrimeMeridian1
        | Ellipsoid1
        | TemporalDatum1
        | VerticalDatum1
        | ImageDatum1
        | EngineeringDatum1
        | GeodeticDatum1
        | ObliqueCartesianCs
        | TemporalCs
        | AffineCs1
        | CylindricalCs1
        | PolarCs1
        | SphericalCs1
        | UserDefinedCs1
        | LinearCs1
        | TimeCs1
        | VerticalCs1
        | CartesianCs1
        | EllipsoidalCs1
        | CoordinateSystemAxis
        | CompoundCrs
        | GeocentricCrs
        | GeographicCrs
        | TemporalCrs
        | ImageCrs
        | EngineeringCrs
        | VerticalCrs
        | GeodeticCrs
        | DerivedCrs
        | ProjectedCrs
        | ConventionalUnit
        | DerivedUnit
        | BaseUnit
        | UnitDefinition
        | Dictionary
        | Definition
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "GenericMetaData",
                    "type": GenericMetaData,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "ParameterValueGroup",
                    "type": ParameterValueGroup,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "ParameterValue",
                    "type": ParameterValue1,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "GridFunction",
                    "type": GridFunction,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "CoverageMappingRule",
                    "type": CoverageMappingRule,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "coverageFunction",
                    "type": CoverageFunction,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "File",
                    "type": File,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "DataBlock",
                    "type": DataBlock,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "QuantityExtent",
                    "type": QuantityExtent,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "CountExtent",
                    "type": CountExtent,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "CategoryExtent",
                    "type": CategoryExtent,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "ValueArray",
                    "type": ValueArray,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "CompositeValue",
                    "type": CompositeValue,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "QuantityList",
                    "type": QuantityList,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "CountList",
                    "type": CountList,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "CategoryList",
                    "type": CategoryList,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "BooleanList",
                    "type": BooleanList,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "Quantity",
                    "type": Quantity,
                    "namespace": "http://www.opengis.net/gml/3.2",
                    "nillable": True,
                },
                {
                    "name": "Count",
                    "type": Count,
                    "namespace": "http://www.opengis.net/gml/3.2",
                    "nillable": True,
                },
                {
                    "name": "Category",
                    "type": Category,
                    "namespace": "http://www.opengis.net/gml/3.2",
                    "nillable": True,
                },
                {
                    "name": "Boolean",
                    "type": Boolean1,
                    "namespace": "http://www.opengis.net/gml/3.2",
                    "nillable": True,
                },
                {
                    "name": "AffinePlacement",
                    "type": AffinePlacement,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "Geodesic",
                    "type": Geodesic,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "GeodesicString",
                    "type": GeodesicString,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "Clothoid",
                    "type": Clothoid,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "OffsetCurve",
                    "type": OffsetCurve,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "Bezier",
                    "type": Bezier,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "BSpline",
                    "type": Bspline,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "CubicSpline",
                    "type": CubicSpline,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "CircleByCenterPoint",
                    "type": CircleByCenterPoint,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "ArcByCenterPoint",
                    "type": ArcByCenterPoint,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "ArcByBulge",
                    "type": ArcByBulge,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "ArcStringByBulge",
                    "type": ArcStringByBulge,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "Circle",
                    "type": Circle,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "Arc",
                    "type": Arc,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "ArcString",
                    "type": ArcString,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "LineStringSegment",
                    "type": LineStringSegment,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "EnvelopeWithTimePeriod",
                    "type": EnvelopeWithTimePeriod,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "Envelope",
                    "type": Envelope,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "Array",
                    "type": ForwardRef("Array"),
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "Bag",
                    "type": ForwardRef("Bag"),
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "TopoComplex",
                    "type": TopoComplex,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "TopoSolid",
                    "type": TopoSolid,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "Face",
                    "type": Face,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "Edge",
                    "type": Edge,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "Node",
                    "type": Node,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "SecondarySurveillanceRadarTimeSlice",
                    "type": SecondarySurveillanceRadarTimeSlice,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "RadarSystemTimeSlice",
                    "type": RadarSystemTimeSlice,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "PrimarySurveillanceRadarTimeSlice",
                    "type": PrimarySurveillanceRadarTimeSlice,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "PrecisionApproachRadarTimeSlice",
                    "type": PrecisionApproachRadarTimeSlice,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "HoldingAssessmentTimeSlice",
                    "type": HoldingAssessmentTimeSlice,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "StandardLevelTableTimeSlice",
                    "type": StandardLevelTableTimeSlice,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "StandardLevelSectorTimeSlice",
                    "type": StandardLevelSectorTimeSlice,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "StandardLevelColumnTimeSlice",
                    "type": StandardLevelColumnTimeSlice,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "SpecialDateTimeSlice",
                    "type": SpecialDateTimeSlice,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "RadioFrequencyAreaTimeSlice",
                    "type": RadioFrequencyAreaTimeSlice,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "SearchRescueServiceTimeSlice",
                    "type": SearchRescueServiceTimeSlice,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "RadioCommunicationChannelTimeSlice",
                    "type": RadioCommunicationChannelTimeSlice,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "PilotControlledLightingTimeSlice",
                    "type": PilotControlledLightingTimeSlice,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "PassengerServiceTimeSlice",
                    "type": PassengerServiceTimeSlice,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "InformationServiceTimeSlice",
                    "type": InformationServiceTimeSlice,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "GroundTrafficControlServiceTimeSlice",
                    "type": GroundTrafficControlServiceTimeSlice,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "FireFightingServiceTimeSlice",
                    "type": FireFightingServiceTimeSlice,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "AirTrafficManagementServiceTimeSlice",
                    "type": AirTrafficManagementServiceTimeSlice,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "AirTrafficControlServiceTimeSlice",
                    "type": AirTrafficControlServiceTimeSlice,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "AirportSuppliesServiceTimeSlice",
                    "type": AirportSuppliesServiceTimeSlice,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "AirportClearanceServiceTimeSlice",
                    "type": AirportClearanceServiceTimeSlice,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "AircraftGroundServiceTimeSlice",
                    "type": AircraftGroundServiceTimeSlice,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "RulesProceduresTimeSlice",
                    "type": RulesProceduresTimeSlice,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "FlightRestrictionTimeSlice",
                    "type": FlightRestrictionTimeSlice,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "AirspaceBorderCrossingTimeSlice",
                    "type": AirspaceBorderCrossingTimeSlice,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "RouteSegmentTimeSlice",
                    "type": RouteSegmentTimeSlice,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "RouteDMETimeSlice",
                    "type": RouteDmetimeSlice,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "RouteTimeSlice",
                    "type": RouteTimeSlice,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "ChangeOverPointTimeSlice",
                    "type": ChangeOverPointTimeSlice,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "ProcedureDMETimeSlice",
                    "type": ProcedureDmetimeSlice,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "NavigationAreaRestrictionTimeSlice",
                    "type": NavigationAreaRestrictionTimeSlice,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "MissedApproachLegTimeSlice",
                    "type": MissedApproachLegTimeSlice,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "IntermediateLegTimeSlice",
                    "type": IntermediateLegTimeSlice,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "InitialLegTimeSlice",
                    "type": InitialLegTimeSlice,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "FinalLegTimeSlice",
                    "type": FinalLegTimeSlice,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "DepartureLegTimeSlice",
                    "type": DepartureLegTimeSlice,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "ArrivalLegTimeSlice",
                    "type": ArrivalLegTimeSlice,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "ArrivalFeederLegTimeSlice",
                    "type": ArrivalFeederLegTimeSlice,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "SafeAltitudeAreaTimeSlice",
                    "type": SafeAltitudeAreaTimeSlice,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "StandardInstrumentDepartureTimeSlice",
                    "type": StandardInstrumentDepartureTimeSlice,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "NavigationAreaTimeSlice",
                    "type": NavigationAreaTimeSlice,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "StandardInstrumentArrivalTimeSlice",
                    "type": StandardInstrumentArrivalTimeSlice,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "CirclingAreaTimeSlice",
                    "type": CirclingAreaTimeSlice,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "TerminalArrivalAreaTimeSlice",
                    "type": TerminalArrivalAreaTimeSlice,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "InstrumentApproachProcedureTimeSlice",
                    "type": InstrumentApproachProcedureTimeSlice,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "UnitTimeSlice",
                    "type": UnitTimeSlice,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "OrganisationAuthorityTimeSlice",
                    "type": OrganisationAuthorityTimeSlice,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "VerticalStructureTimeSlice",
                    "type": VerticalStructureTimeSlice,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "ObstacleAreaTimeSlice",
                    "type": ObstacleAreaTimeSlice,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "AeronauticalGroundLightTimeSlice",
                    "type": AeronauticalGroundLightTimeSlice,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "SignificantPointInAirspaceTimeSlice",
                    "type": SignificantPointInAirspaceTimeSlice,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "DesignatedPointTimeSlice",
                    "type": DesignatedPointTimeSlice,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "DistanceIndicationTimeSlice",
                    "type": DistanceIndicationTimeSlice,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "AngleIndicationTimeSlice",
                    "type": AngleIndicationTimeSlice,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "VORTimeSlice",
                    "type": VortimeSlice,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "TACANTimeSlice",
                    "type": TacantimeSlice,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "SpecialNavigationSystemTimeSlice",
                    "type": SpecialNavigationSystemTimeSlice,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "SpecialNavigationStationTimeSlice",
                    "type": SpecialNavigationStationTimeSlice,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "SDFTimeSlice",
                    "type": SdftimeSlice,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "NDBTimeSlice",
                    "type": NdbtimeSlice,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "NavaidTimeSlice",
                    "type": NavaidTimeSlice,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "MarkerBeaconTimeSlice",
                    "type": MarkerBeaconTimeSlice,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "LocalizerTimeSlice",
                    "type": LocalizerTimeSlice,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "GlidepathTimeSlice",
                    "type": GlidepathTimeSlice,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "ElevationTimeSlice",
                    "type": ElevationTimeSlice,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "DMETimeSlice",
                    "type": DmetimeSlice,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "DirectionFinderTimeSlice",
                    "type": DirectionFinderTimeSlice,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "CheckpointVORTimeSlice",
                    "type": CheckpointVortimeSlice,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "CheckpointINSTimeSlice",
                    "type": CheckpointInstimeSlice,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "AzimuthTimeSlice",
                    "type": AzimuthTimeSlice,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "UnplannedHoldingTimeSlice",
                    "type": UnplannedHoldingTimeSlice,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "HoldingPatternTimeSlice",
                    "type": HoldingPatternTimeSlice,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "GeoBorderTimeSlice",
                    "type": GeoBorderTimeSlice,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "AuthorityForAirspaceTimeSlice",
                    "type": AuthorityForAirspaceTimeSlice,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "AirspaceTimeSlice",
                    "type": AirspaceTimeSlice,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "TaxiwayElementTimeSlice",
                    "type": TaxiwayElementTimeSlice,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "TaxiwayTimeSlice",
                    "type": TaxiwayTimeSlice,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "TaxiHoldingPositionTimeSlice",
                    "type": TaxiHoldingPositionTimeSlice,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "GuidanceLineTimeSlice",
                    "type": GuidanceLineTimeSlice,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "SeaplaneRampSiteTimeSlice",
                    "type": SeaplaneRampSiteTimeSlice,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "SeaplaneLandingAreaTimeSlice",
                    "type": SeaplaneLandingAreaTimeSlice,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "MarkingBuoyTimeSlice",
                    "type": MarkingBuoyTimeSlice,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "FloatingDockSiteTimeSlice",
                    "type": FloatingDockSiteTimeSlice,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "VisualGlideSlopeIndicatorTimeSlice",
                    "type": VisualGlideSlopeIndicatorTimeSlice,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "RunwayVisualRangeTimeSlice",
                    "type": RunwayVisualRangeTimeSlice,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "RunwayProtectAreaTimeSlice",
                    "type": RunwayProtectAreaTimeSlice,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "RunwayElementTimeSlice",
                    "type": RunwayElementTimeSlice,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "RunwayDirectionTimeSlice",
                    "type": RunwayDirectionTimeSlice,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "RunwayCentrelinePointTimeSlice",
                    "type": RunwayCentrelinePointTimeSlice,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "RunwayBlastPadTimeSlice",
                    "type": RunwayBlastPadTimeSlice,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "RunwayTimeSlice",
                    "type": RunwayTimeSlice,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "ArrestingGearTimeSlice",
                    "type": ArrestingGearTimeSlice,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "TouchDownLiftOffMarkingTimeSlice",
                    "type": TouchDownLiftOffMarkingTimeSlice,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "TaxiwayMarkingTimeSlice",
                    "type": TaxiwayMarkingTimeSlice,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "TaxiHoldingPositionMarkingTimeSlice",
                    "type": TaxiHoldingPositionMarkingTimeSlice,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "StandMarkingTimeSlice",
                    "type": StandMarkingTimeSlice,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "RunwayMarkingTimeSlice",
                    "type": RunwayMarkingTimeSlice,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "GuidanceLineMarkingTimeSlice",
                    "type": GuidanceLineMarkingTimeSlice,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "DeicingAreaMarkingTimeSlice",
                    "type": DeicingAreaMarkingTimeSlice,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "ApronMarkingTimeSlice",
                    "type": ApronMarkingTimeSlice,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "AirportProtectionAreaMarkingTimeSlice",
                    "type": AirportProtectionAreaMarkingTimeSlice,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "TouchDownLiftOffLightSystemTimeSlice",
                    "type": TouchDownLiftOffLightSystemTimeSlice,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "TaxiwayLightSystemTimeSlice",
                    "type": TaxiwayLightSystemTimeSlice,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "TaxiHoldingPositionLightSystemTimeSlice",
                    "type": TaxiHoldingPositionLightSystemTimeSlice,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "RunwayProtectAreaLightSystemTimeSlice",
                    "type": RunwayProtectAreaLightSystemTimeSlice,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "RunwayDirectionLightSystemTimeSlice",
                    "type": RunwayDirectionLightSystemTimeSlice,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "GuidanceLineLightSystemTimeSlice",
                    "type": GuidanceLineLightSystemTimeSlice,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "ApronLightSystemTimeSlice",
                    "type": ApronLightSystemTimeSlice,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "ApproachLightingSystemTimeSlice",
                    "type": ApproachLightingSystemTimeSlice,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "TouchDownLiftOffSafeAreaTimeSlice",
                    "type": TouchDownLiftOffSafeAreaTimeSlice,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "TouchDownLiftOffTimeSlice",
                    "type": TouchDownLiftOffTimeSlice,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "RoadTimeSlice",
                    "type": RoadTimeSlice,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "PassengerLoadingBridgeTimeSlice",
                    "type": PassengerLoadingBridgeTimeSlice,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "DeicingAreaTimeSlice",
                    "type": DeicingAreaTimeSlice,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "ApronElementTimeSlice",
                    "type": ApronElementTimeSlice,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "ApronTimeSlice",
                    "type": ApronTimeSlice,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "AircraftStandTimeSlice",
                    "type": AircraftStandTimeSlice,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "WorkAreaTimeSlice",
                    "type": WorkAreaTimeSlice,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "SurveyControlPointTimeSlice",
                    "type": SurveyControlPointTimeSlice,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "NonMovementAreaTimeSlice",
                    "type": NonMovementAreaTimeSlice,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "AltimeterSourceTimeSlice",
                    "type": AltimeterSourceTimeSlice,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "AirportHotSpotTimeSlice",
                    "type": AirportHotSpotTimeSlice,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "AirportHeliportCollocationTimeSlice",
                    "type": AirportHeliportCollocationTimeSlice,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "AirportHeliportTimeSlice",
                    "type": AirportHeliportTimeSlice,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "AerialRefuellingTimeSlice",
                    "type": AerialRefuellingTimeSlice,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "MovingObjectStatus",
                    "type": MovingObjectStatus,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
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
                    "name": "TimeTopologyComplex",
                    "type": TimeTopologyComplex,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "TimeEdge",
                    "type": TimeEdge,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "TimeNode",
                    "type": TimeNode,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "TimePeriod",
                    "type": TimePeriod,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "TimeInstant",
                    "type": TimeInstant,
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
                {
                    "name": "DefinitionProxy",
                    "type": DefinitionProxy,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "DefinitionCollection",
                    "type": DefinitionCollection,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "TimeOrdinalReferenceSystem",
                    "type": TimeOrdinalReferenceSystem,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "TimeClock",
                    "type": TimeClock,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "TimeCalendar",
                    "type": TimeCalendar,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "TimeCoordinateSystem",
                    "type": TimeCoordinateSystem,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "TimeReferenceSystem",
                    "type": TimeReferenceSystem,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "OperationParameterGroup",
                    "type": OperationParameterGroup,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "OperationParameter",
                    "type": OperationParameter1,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "OperationMethod",
                    "type": OperationMethod,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "ConcatenatedOperation",
                    "type": ConcatenatedOperation,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "Transformation",
                    "type": Transformation,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "Conversion",
                    "type": Conversion1,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "PassThroughOperation",
                    "type": PassThroughOperation,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "PrimeMeridian",
                    "type": PrimeMeridian1,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "Ellipsoid",
                    "type": Ellipsoid1,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "TemporalDatum",
                    "type": TemporalDatum1,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "VerticalDatum",
                    "type": VerticalDatum1,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "ImageDatum",
                    "type": ImageDatum1,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "EngineeringDatum",
                    "type": EngineeringDatum1,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "GeodeticDatum",
                    "type": GeodeticDatum1,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "ObliqueCartesianCS",
                    "type": ObliqueCartesianCs,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "TemporalCS",
                    "type": TemporalCs,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "AffineCS",
                    "type": AffineCs1,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "CylindricalCS",
                    "type": CylindricalCs1,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "PolarCS",
                    "type": PolarCs1,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "SphericalCS",
                    "type": SphericalCs1,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "UserDefinedCS",
                    "type": UserDefinedCs1,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "LinearCS",
                    "type": LinearCs1,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "TimeCS",
                    "type": TimeCs1,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "VerticalCS",
                    "type": VerticalCs1,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "CartesianCS",
                    "type": CartesianCs1,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "EllipsoidalCS",
                    "type": EllipsoidalCs1,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "CoordinateSystemAxis",
                    "type": CoordinateSystemAxis,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "CompoundCRS",
                    "type": CompoundCrs,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "GeocentricCRS",
                    "type": GeocentricCrs,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "GeographicCRS",
                    "type": GeographicCrs,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "TemporalCRS",
                    "type": TemporalCrs,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "ImageCRS",
                    "type": ImageCrs,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "EngineeringCRS",
                    "type": EngineeringCrs,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "VerticalCRS",
                    "type": VerticalCrs,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "GeodeticCRS",
                    "type": GeodeticCrs,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "DerivedCRS",
                    "type": DerivedCrs,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "ProjectedCRS",
                    "type": ProjectedCrs,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "ConventionalUnit",
                    "type": ConventionalUnit,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "DerivedUnit",
                    "type": DerivedUnit,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "BaseUnit",
                    "type": BaseUnit,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "UnitDefinition",
                    "type": UnitDefinition,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "Dictionary",
                    "type": Dictionary,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "Definition",
                    "type": Definition,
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


@dataclass(kw_only=True)
class Members(ArrayAssociationType):
    class Meta:
        name = "members"
        namespace = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class ArrayType(AbstractGmltype):
    members: Members | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.opengis.net/gml/3.2",
        },
    )


@dataclass(kw_only=True)
class BagType(AbstractGmltype):
    member: list[Member] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://www.opengis.net/gml/3.2",
        },
    )
    members: Members | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.opengis.net/gml/3.2",
        },
    )


@dataclass(kw_only=True)
class Array(ArrayType):
    class Meta:
        namespace = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class Bag(BagType):
    class Meta:
        namespace = "http://www.opengis.net/gml/3.2"
