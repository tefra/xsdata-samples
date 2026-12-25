from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.aerial_refuelling_time_slice import AerialRefuellingTimeSlice
from aixm.models.aeronautical_ground_light_time_slice import (
    AeronauticalGroundLightTimeSlice,
)
from aixm.models.air_traffic_control_service_time_slice import (
    AirTrafficControlServiceTimeSlice,
)
from aixm.models.air_traffic_management_service_time_slice import (
    AirTrafficManagementServiceTimeSlice,
)
from aixm.models.aircraft_ground_service_time_slice import (
    AircraftGroundServiceTimeSlice,
)
from aixm.models.aircraft_stand_time_slice import AircraftStandTimeSlice
from aixm.models.airport_clearance_service_time_slice import (
    AirportClearanceServiceTimeSlice,
)
from aixm.models.airport_heliport_collocation_time_slice import (
    AirportHeliportCollocationTimeSlice,
)
from aixm.models.airport_heliport_time_slice import AirportHeliportTimeSlice
from aixm.models.airport_hot_spot_time_slice import AirportHotSpotTimeSlice
from aixm.models.airport_protection_area_marking_time_slice import (
    AirportProtectionAreaMarkingTimeSlice,
)
from aixm.models.airport_supplies_service_time_slice import (
    AirportSuppliesServiceTimeSlice,
)
from aixm.models.airspace_border_crossing_time_slice import (
    AirspaceBorderCrossingTimeSlice,
)
from aixm.models.airspace_time_slice import AirspaceTimeSlice
from aixm.models.altimeter_source_time_slice import AltimeterSourceTimeSlice
from aixm.models.angle_indication_time_slice import AngleIndicationTimeSlice
from aixm.models.approach_lighting_system_time_slice import (
    ApproachLightingSystemTimeSlice,
)
from aixm.models.apron_element_time_slice import ApronElementTimeSlice
from aixm.models.apron_light_system_time_slice import ApronLightSystemTimeSlice
from aixm.models.apron_marking_time_slice import ApronMarkingTimeSlice
from aixm.models.apron_time_slice import ApronTimeSlice
from aixm.models.arresting_gear_time_slice import ArrestingGearTimeSlice
from aixm.models.arrival_feeder_leg_time_slice import ArrivalFeederLegTimeSlice
from aixm.models.arrival_leg_time_slice import ArrivalLegTimeSlice
from aixm.models.authority_for_airspace_time_slice import (
    AuthorityForAirspaceTimeSlice,
)
from aixm.models.azimuth_time_slice import AzimuthTimeSlice
from aixm.models.change_over_point_time_slice import ChangeOverPointTimeSlice
from aixm.models.checkpoint_instime_slice import CheckpointInstimeSlice
from aixm.models.checkpoint_vortime_slice import CheckpointVortimeSlice
from aixm.models.circling_area_time_slice import CirclingAreaTimeSlice
from aixm.models.deicing_area_marking_time_slice import (
    DeicingAreaMarkingTimeSlice,
)
from aixm.models.deicing_area_time_slice import DeicingAreaTimeSlice
from aixm.models.departure_leg_time_slice import DepartureLegTimeSlice
from aixm.models.designated_point_time_slice import DesignatedPointTimeSlice
from aixm.models.direction_finder_time_slice import DirectionFinderTimeSlice
from aixm.models.distance_indication_time_slice import (
    DistanceIndicationTimeSlice,
)
from aixm.models.dmetime_slice import DmetimeSlice
from aixm.models.elevation_time_slice import ElevationTimeSlice
from aixm.models.final_leg_time_slice import FinalLegTimeSlice
from aixm.models.fire_fighting_service_time_slice import (
    FireFightingServiceTimeSlice,
)
from aixm.models.flight_restriction_time_slice import (
    FlightRestrictionTimeSlice,
)
from aixm.models.floating_dock_site_time_slice import FloatingDockSiteTimeSlice
from aixm.models.geo_border_time_slice import GeoBorderTimeSlice
from aixm.models.glidepath_time_slice import GlidepathTimeSlice
from aixm.models.ground_traffic_control_service_time_slice import (
    GroundTrafficControlServiceTimeSlice,
)
from aixm.models.guidance_line_light_system_time_slice import (
    GuidanceLineLightSystemTimeSlice,
)
from aixm.models.guidance_line_marking_time_slice import (
    GuidanceLineMarkingTimeSlice,
)
from aixm.models.guidance_line_time_slice import GuidanceLineTimeSlice
from aixm.models.holding_assessment_time_slice import (
    HoldingAssessmentTimeSlice,
)
from aixm.models.holding_pattern_time_slice import HoldingPatternTimeSlice
from aixm.models.information_service_time_slice import (
    InformationServiceTimeSlice,
)
from aixm.models.initial_leg_time_slice import InitialLegTimeSlice
from aixm.models.instrument_approach_procedure_time_slice import (
    InstrumentApproachProcedureTimeSlice,
)
from aixm.models.intermediate_leg_time_slice import IntermediateLegTimeSlice
from aixm.models.localizer_time_slice import LocalizerTimeSlice
from aixm.models.marker_beacon_time_slice import MarkerBeaconTimeSlice
from aixm.models.marking_buoy_time_slice import MarkingBuoyTimeSlice
from aixm.models.missed_approach_leg_time_slice import (
    MissedApproachLegTimeSlice,
)
from aixm.models.moving_object_status import MovingObjectStatus
from aixm.models.navaid_time_slice import NavaidTimeSlice
from aixm.models.navigation_area_restriction_time_slice import (
    NavigationAreaRestrictionTimeSlice,
)
from aixm.models.navigation_area_time_slice import NavigationAreaTimeSlice
from aixm.models.ndbtime_slice import NdbtimeSlice
from aixm.models.non_movement_area_time_slice import NonMovementAreaTimeSlice
from aixm.models.obstacle_area_time_slice import ObstacleAreaTimeSlice
from aixm.models.organisation_authority_time_slice import (
    OrganisationAuthorityTimeSlice,
)
from aixm.models.passenger_loading_bridge_time_slice import (
    PassengerLoadingBridgeTimeSlice,
)
from aixm.models.passenger_service_time_slice import PassengerServiceTimeSlice
from aixm.models.pilot_controlled_lighting_time_slice import (
    PilotControlledLightingTimeSlice,
)
from aixm.models.precision_approach_radar_time_slice import (
    PrecisionApproachRadarTimeSlice,
)
from aixm.models.primary_surveillance_radar_time_slice import (
    PrimarySurveillanceRadarTimeSlice,
)
from aixm.models.procedure_dmetime_slice import ProcedureDmetimeSlice
from aixm.models.radar_system_time_slice import RadarSystemTimeSlice
from aixm.models.radio_communication_channel_time_slice import (
    RadioCommunicationChannelTimeSlice,
)
from aixm.models.radio_frequency_area_time_slice import (
    RadioFrequencyAreaTimeSlice,
)
from aixm.models.road_time_slice import RoadTimeSlice
from aixm.models.route_dmetime_slice import RouteDmetimeSlice
from aixm.models.route_segment_time_slice import RouteSegmentTimeSlice
from aixm.models.route_time_slice import RouteTimeSlice
from aixm.models.rules_procedures_time_slice import RulesProceduresTimeSlice
from aixm.models.runway_blast_pad_time_slice import RunwayBlastPadTimeSlice
from aixm.models.runway_centreline_point_time_slice import (
    RunwayCentrelinePointTimeSlice,
)
from aixm.models.runway_direction_light_system_time_slice import (
    RunwayDirectionLightSystemTimeSlice,
)
from aixm.models.runway_direction_time_slice import RunwayDirectionTimeSlice
from aixm.models.runway_element_time_slice import RunwayElementTimeSlice
from aixm.models.runway_marking_time_slice import RunwayMarkingTimeSlice
from aixm.models.runway_protect_area_light_system_time_slice import (
    RunwayProtectAreaLightSystemTimeSlice,
)
from aixm.models.runway_protect_area_time_slice import (
    RunwayProtectAreaTimeSlice,
)
from aixm.models.runway_time_slice import RunwayTimeSlice
from aixm.models.runway_visual_range_time_slice import (
    RunwayVisualRangeTimeSlice,
)
from aixm.models.safe_altitude_area_time_slice import SafeAltitudeAreaTimeSlice
from aixm.models.sdftime_slice import SdftimeSlice
from aixm.models.seaplane_landing_area_time_slice import (
    SeaplaneLandingAreaTimeSlice,
)
from aixm.models.seaplane_ramp_site_time_slice import SeaplaneRampSiteTimeSlice
from aixm.models.search_rescue_service_time_slice import (
    SearchRescueServiceTimeSlice,
)
from aixm.models.secondary_surveillance_radar_time_slice import (
    SecondarySurveillanceRadarTimeSlice,
)
from aixm.models.significant_point_in_airspace_time_slice import (
    SignificantPointInAirspaceTimeSlice,
)
from aixm.models.special_date_time_slice import SpecialDateTimeSlice
from aixm.models.special_navigation_station_time_slice import (
    SpecialNavigationStationTimeSlice,
)
from aixm.models.special_navigation_system_time_slice import (
    SpecialNavigationSystemTimeSlice,
)
from aixm.models.stand_marking_time_slice import StandMarkingTimeSlice
from aixm.models.standard_instrument_arrival_time_slice import (
    StandardInstrumentArrivalTimeSlice,
)
from aixm.models.standard_instrument_departure_time_slice import (
    StandardInstrumentDepartureTimeSlice,
)
from aixm.models.standard_level_column_time_slice import (
    StandardLevelColumnTimeSlice,
)
from aixm.models.standard_level_sector_time_slice import (
    StandardLevelSectorTimeSlice,
)
from aixm.models.standard_level_table_time_slice import (
    StandardLevelTableTimeSlice,
)
from aixm.models.survey_control_point_time_slice import (
    SurveyControlPointTimeSlice,
)
from aixm.models.tacantime_slice import TacantimeSlice
from aixm.models.taxi_holding_position_light_system_time_slice import (
    TaxiHoldingPositionLightSystemTimeSlice,
)
from aixm.models.taxi_holding_position_marking_time_slice import (
    TaxiHoldingPositionMarkingTimeSlice,
)
from aixm.models.taxi_holding_position_time_slice import (
    TaxiHoldingPositionTimeSlice,
)
from aixm.models.taxiway_element_time_slice import TaxiwayElementTimeSlice
from aixm.models.taxiway_light_system_time_slice import (
    TaxiwayLightSystemTimeSlice,
)
from aixm.models.taxiway_marking_time_slice import TaxiwayMarkingTimeSlice
from aixm.models.taxiway_time_slice import TaxiwayTimeSlice
from aixm.models.terminal_arrival_area_time_slice import (
    TerminalArrivalAreaTimeSlice,
)
from aixm.models.touch_down_lift_off_light_system_time_slice import (
    TouchDownLiftOffLightSystemTimeSlice,
)
from aixm.models.touch_down_lift_off_marking_time_slice import (
    TouchDownLiftOffMarkingTimeSlice,
)
from aixm.models.touch_down_lift_off_safe_area_time_slice import (
    TouchDownLiftOffSafeAreaTimeSlice,
)
from aixm.models.touch_down_lift_off_time_slice import (
    TouchDownLiftOffTimeSlice,
)
from aixm.models.unit_time_slice import UnitTimeSlice
from aixm.models.unplanned_holding_time_slice import UnplannedHoldingTimeSlice
from aixm.models.vertical_structure_time_slice import (
    VerticalStructureTimeSlice,
)
from aixm.models.visual_glide_slope_indicator_time_slice import (
    VisualGlideSlopeIndicatorTimeSlice,
)
from aixm.models.vortime_slice import VortimeSlice
from aixm.models.work_area_time_slice import WorkAreaTimeSlice

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class HistoryPropertyType:
    choice: list[
        SecondarySurveillanceRadarTimeSlice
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
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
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
            ),
            "min_occurs": 1,
        },
    )
    owns: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
