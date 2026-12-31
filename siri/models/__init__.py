from siri.models.abnormal_traffic import AbnormalTraffic
from siri.models.abnormal_traffic_type_enum import AbnormalTrafficTypeEnum
from siri.models.abstract_association_role import AbstractAssociationRole
from siri.models.abstract_call_structure import AbstractCallStructure
from siri.models.abstract_capabilities_structure import (
    AbstractCapabilitiesStructure,
)
from siri.models.abstract_control_action_header_structure import (
    AbstractControlActionHeaderStructure,
)
from siri.models.abstract_curve import AbstractCurve
from siri.models.abstract_curve_type import AbstractCurveType
from siri.models.abstract_discovery_delivery import AbstractDiscoveryDelivery
from siri.models.abstract_discovery_delivery_structure import (
    AbstractDiscoveryDeliveryStructure,
)
from siri.models.abstract_discovery_request import AbstractDiscoveryRequest
from siri.models.abstract_discovery_request_structure import (
    AbstractDiscoveryRequestStructure,
)
from siri.models.abstract_distributor_item_structure import (
    AbstractDistributorItemStructure,
)
from siri.models.abstract_equipment_structure import AbstractEquipmentStructure
from siri.models.abstract_feeder_item_structure import (
    AbstractFeederItemStructure,
)
from siri.models.abstract_functional_service_capabilities_request import (
    AbstractFunctionalServiceCapabilitiesRequest,
)
from siri.models.abstract_functional_service_capabilities_response import (
    AbstractFunctionalServiceCapabilitiesResponse,
)
from siri.models.abstract_functional_service_delivery import (
    AbstractFunctionalServiceDelivery,
)
from siri.models.abstract_functional_service_request import (
    AbstractFunctionalServiceRequest,
)
from siri.models.abstract_functional_service_request_structure import (
    AbstractFunctionalServiceRequestStructure,
)
from siri.models.abstract_functional_service_subscription_request import (
    AbstractFunctionalServiceSubscriptionRequest,
)
from siri.models.abstract_geometric_primitive import AbstractGeometricPrimitive
from siri.models.abstract_geometric_primitive_type import (
    AbstractGeometricPrimitiveType,
)
from siri.models.abstract_geometry import AbstractGeometry
from siri.models.abstract_geometry_type import AbstractGeometryType
from siri.models.abstract_gml import AbstractGml
from siri.models.abstract_gmltype import AbstractGmltype
from siri.models.abstract_identified_item_structure import (
    AbstractIdentifiedItemStructure,
)
from siri.models.abstract_inline_property import AbstractInlineProperty
from siri.models.abstract_item_structure import AbstractItemStructure
from siri.models.abstract_member_type import AbstractMemberType
from siri.models.abstract_metadata_property_type import (
    AbstractMetadataPropertyType,
)
from siri.models.abstract_monitored_call_structure import (
    AbstractMonitoredCallStructure,
)
from siri.models.abstract_notification_structure import (
    AbstractNotificationStructure,
)
from siri.models.abstract_object import AbstractObject
from siri.models.abstract_permission_structure import (
    AbstractPermissionStructure,
)
from siri.models.abstract_projection import AbstractProjection
from siri.models.abstract_reference import AbstractReference
from siri.models.abstract_referencing_item_structure import (
    AbstractReferencingItemStructure,
)
from siri.models.abstract_request import AbstractRequest
from siri.models.abstract_request_structure import AbstractRequestStructure
from siri.models.abstract_required_identified_item_structure import (
    AbstractRequiredIdentifiedItemStructure,
)
from siri.models.abstract_required_referencing_item_structure import (
    AbstractRequiredReferencingItemStructure,
)
from siri.models.abstract_response import AbstractResponse
from siri.models.abstract_ring import AbstractRing
from siri.models.abstract_ring_property_type import AbstractRingPropertyType
from siri.models.abstract_ring_type import AbstractRingType
from siri.models.abstract_service_capabilities_response_structure import (
    AbstractServiceCapabilitiesResponseStructure,
)
from siri.models.abstract_service_delivery_structure import (
    AbstractServiceDeliveryStructure,
)
from siri.models.abstract_service_journey_interchange_structure import (
    AbstractServiceJourneyInterchangeStructure,
)
from siri.models.abstract_service_request import AbstractServiceRequest
from siri.models.abstract_service_request_structure import (
    AbstractServiceRequestStructure,
)
from siri.models.abstract_situation_element_structure import (
    AbstractSituationElementStructure,
)
from siri.models.abstract_strict_association_role import (
    AbstractStrictAssociationRole,
)
from siri.models.abstract_subscription_request_structure import (
    AbstractSubscriptionRequestStructure,
)
from siri.models.abstract_subscription_structure import (
    AbstractSubscriptionStructure,
)
from siri.models.abstract_surface import AbstractSurface
from siri.models.abstract_surface_type import AbstractSurfaceType
from siri.models.abstract_topic_permission_structure import (
    AbstractTopicPermissionStructure,
)
from siri.models.abstract_tracked_request import AbstractTrackedRequest
from siri.models.access_facility import AccessFacility
from siri.models.access_facility_enumeration import AccessFacilityEnumeration
from siri.models.access_link_ref import AccessLinkRef
from siri.models.access_link_ref_structure import AccessLinkRefStructure
from siri.models.access_modes_enumeration import AccessModesEnumeration
from siri.models.access_not_allowed_error import AccessNotAllowedError
from siri.models.access_not_allowed_error_structure import (
    AccessNotAllowedErrorStructure,
)
from siri.models.access_path_link_ref_structure import (
    AccessPathLinkRefStructure,
)
from siri.models.access_space_ref_structure import AccessSpaceRefStructure
from siri.models.accessibility_assessment_structure import (
    AccessibilityAssessmentStructure,
)
from siri.models.accessibility_enumeration import AccessibilityEnumeration
from siri.models.accessibility_feature_enumeration_1 import (
    AccessibilityFeatureEnumeration1,
)
from siri.models.accessibility_feature_enumeration_2 import (
    AccessibilityFeatureEnumeration2,
)
from siri.models.accessibility_limitation_structure import (
    AccessibilityLimitationStructure,
)
from siri.models.accessibility_needs_filter_structure import (
    AccessibilityNeedsFilterStructure,
)
from siri.models.accessibility_structure import AccessibilityStructure
from siri.models.accident import Accident
from siri.models.accident_cause_enum import AccidentCauseEnum
from siri.models.accident_type_enum import AccidentTypeEnum
from siri.models.accommodation_facility import AccommodationFacility
from siri.models.accommodation_facility_enumeration import (
    AccommodationFacilityEnumeration,
)
from siri.models.action_data_structure import ActionDataStructure
from siri.models.action_status_enumeration import ActionStatusEnumeration
from siri.models.actions_structure import ActionsStructure
from siri.models.activity import Activity
from siri.models.actual_arrival_time import ActualArrivalTime
from siri.models.actual_departure_time import ActualDepartureTime
from siri.models.actual_headway_interval import ActualHeadwayInterval
from siri.models.administrative_area_ref_structure import (
    AdministrativeAreaRefStructure,
)
from siri.models.administrative_area_refs_structure import (
    AdministrativeAreaRefsStructure,
)
from siri.models.administrative_area_versioned_ref_structure import (
    AdministrativeAreaVersionedRefStructure,
)
from siri.models.administrator_ref_structure import AdministratorRefStructure
from siri.models.administrator_versioned_ref_structure import (
    AdministratorVersionedRefStructure,
)
from siri.models.advice_ref_structure import AdviceRefStructure
from siri.models.advice_type_enumeration import AdviceTypeEnumeration
from siri.models.affected_call_structure import AffectedCallStructure
from siri.models.affected_connection_link_structure import (
    AffectedConnectionLinkStructure,
)
from siri.models.affected_facility_structure import AffectedFacilityStructure
from siri.models.affected_interchange_structure import (
    AffectedInterchangeStructure,
)
from siri.models.affected_line_structure import AffectedLineStructure
from siri.models.affected_line_without_stop_structure import (
    AffectedLineWithoutStopStructure,
)
from siri.models.affected_modes_structure import AffectedModesStructure
from siri.models.affected_network_structure import AffectedNetworkStructure
from siri.models.affected_operator_structure import AffectedOperatorStructure
from siri.models.affected_path_link_structure import AffectedPathLinkStructure
from siri.models.affected_place_structure import AffectedPlaceStructure
from siri.models.affected_road_structure import AffectedRoadStructure
from siri.models.affected_roads_structure import AffectedRoadsStructure
from siri.models.affected_route_structure import AffectedRouteStructure
from siri.models.affected_section_structure import AffectedSectionStructure
from siri.models.affected_stop_place_component_structure import (
    AffectedStopPlaceComponentStructure,
)
from siri.models.affected_stop_place_element_structure import (
    AffectedStopPlaceElementStructure,
)
from siri.models.affected_stop_place_structure import (
    AffectedStopPlaceStructure,
)
from siri.models.affected_stop_place_without_line_structure import (
    AffectedStopPlaceWithoutLineStructure,
)
from siri.models.affected_stop_point_structure import (
    AffectedStopPointStructure,
)
from siri.models.affected_stop_point_without_line_structure import (
    AffectedStopPointWithoutLineStructure,
)
from siri.models.affected_vehicle_journey_structure import (
    AffectedVehicleJourneyStructure,
)
from siri.models.affected_vehicle_structure import AffectedVehicleStructure
from siri.models.affects_scope_structure import AffectsScopeStructure
from siri.models.aimed_arrival_time import AimedArrivalTime
from siri.models.aimed_arrival_time_of_feeder import AimedArrivalTimeOfFeeder
from siri.models.aimed_departure_time import AimedDepartureTime
from siri.models.aimed_departure_time_of_distributor import (
    AimedDepartureTimeOfDistributor,
)
from siri.models.aimed_flexible_area import AimedFlexibleArea
from siri.models.aimed_flexible_area_ref import AimedFlexibleAreaRef
from siri.models.aimed_headway_interval import AimedHeadwayInterval
from siri.models.aimed_latest_passenger_access_time import (
    AimedLatestPassengerAccessTime,
)
from siri.models.aimed_location_name import AimedLocationName
from siri.models.air_submode import AirSubmode
from siri.models.air_submodes_of_transport_enumeration import (
    AirSubmodesOfTransportEnumeration,
)
from siri.models.alert_carea import AlertCarea
from siri.models.alert_cause import AlertCause
from siri.models.alert_cause_enumeration import AlertCauseEnumeration
from siri.models.alert_cdirection import AlertCdirection
from siri.models.alert_cdirection_enum import AlertCdirectionEnum
from siri.models.alert_clinear import AlertClinear
from siri.models.alert_clinear_by_code import AlertClinearByCode
from siri.models.alert_clocation import AlertClocation
from siri.models.alert_cmethod2_linear import AlertCmethod2Linear
from siri.models.alert_cmethod2_point import AlertCmethod2Point
from siri.models.alert_cmethod2_primary_point_location import (
    AlertCmethod2PrimaryPointLocation,
)
from siri.models.alert_cmethod2_secondary_point_location import (
    AlertCmethod2SecondaryPointLocation,
)
from siri.models.alert_cmethod4_linear import AlertCmethod4Linear
from siri.models.alert_cmethod4_point import AlertCmethod4Point
from siri.models.alert_cmethod4_primary_point_location import (
    AlertCmethod4PrimaryPointLocation,
)
from siri.models.alert_cmethod4_secondary_point_location import (
    AlertCmethod4SecondaryPointLocation,
)
from siri.models.alert_cpoint import AlertCpoint
from siri.models.alias_structure import AliasStructure
from siri.models.all_facilities_feature_structure import (
    AllFacilitiesFeatureStructure,
)
from siri.models.all_modes_enumeration import AllModesEnumeration
from siri.models.allocated_stop_point import AllocatedStopPoint
from siri.models.allow_all import AllowAll
from siri.models.allowed_resource_usage_exceeded_error import (
    AllowedResourceUsageExceededError,
)
from siri.models.allowed_resource_usage_exceeded_error_structure import (
    AllowedResourceUsageExceededErrorStructure,
)
from siri.models.animal_presence_obstruction import AnimalPresenceObstruction
from siri.models.animal_presence_type_enum import AnimalPresenceTypeEnum
from siri.models.annotated_connection_link_ref import (
    AnnotatedConnectionLinkRef,
)
from siri.models.annotated_connection_link_structure import (
    AnnotatedConnectionLinkStructure,
)
from siri.models.annotated_destination_structure import (
    AnnotatedDestinationStructure,
)
from siri.models.annotated_facility_structure import AnnotatedFacilityStructure
from siri.models.annotated_line_ref import AnnotatedLineRef
from siri.models.annotated_line_structure import AnnotatedLineStructure
from siri.models.annotated_stop_point_ref import AnnotatedStopPointRef
from siri.models.annotated_stop_point_structure import (
    AnnotatedStopPointStructure,
)
from siri.models.area import Area
from siri.models.area_destination import AreaDestination
from siri.models.area_of_interest_enum import AreaOfInterestEnum
from siri.models.arrival_boarding_activity import ArrivalBoardingActivity
from siri.models.arrival_boarding_activity_enumeration import (
    ArrivalBoardingActivityEnumeration,
)
from siri.models.arrival_cancellation_reason import ArrivalCancellationReason
from siri.models.arrival_formation_assignment import ArrivalFormationAssignment
from siri.models.arrival_operator_refs import ArrivalOperatorRefs
from siri.models.arrival_orientation_relative_to_quay import (
    ArrivalOrientationRelativeToQuay,
)
from siri.models.arrival_platform_name import ArrivalPlatformName
from siri.models.arrival_proximity_text import ArrivalProximityText
from siri.models.arrival_status import ArrivalStatus
from siri.models.assistance_facility import AssistanceFacility
from siri.models.assistance_facility_enumeration import (
    AssistanceFacilityEnumeration,
)
from siri.models.association_name import AssociationName
from siri.models.association_role_type import AssociationRoleType
from siri.models.audible_signals_available import AudibleSignalsAvailable
from siri.models.audience_enumeration import AudienceEnumeration
from siri.models.authenticated_request import AuthenticatedRequest
from siri.models.authenticated_request_structure import (
    AuthenticatedRequestStructure,
)
from siri.models.authority_operation import AuthorityOperation
from siri.models.authority_operation_type_enum import (
    AuthorityOperationTypeEnum,
)
from siri.models.authority_ref_structure import AuthorityRefStructure
from siri.models.axle_spacing import AxleSpacing
from siri.models.axle_weight import AxleWeight
from siri.models.basic_data_value import BasicDataValue
from siri.models.beyond_data_horizon import BeyondDataHorizon
from siri.models.beyond_data_horizon_error_structure import (
    BeyondDataHorizonErrorStructure,
)
from siri.models.block_ref_structure import BlockRefStructure
from siri.models.blocking_structure import BlockingStructure
from siri.models.boarding_position_ref_structure_1 import (
    BoardingPositionRefStructure1,
)
from siri.models.boarding_position_ref_structure_2 import (
    BoardingPositionRefStructure2,
)
from siri.models.boarding_structure import BoardingStructure
from siri.models.booking_status_enumeration import BookingStatusEnumeration
from siri.models.booking_status_type import BookingStatusType
from siri.models.bounding_box_structure import BoundingBoxStructure
from siri.models.branding_ref_structure import BrandingRefStructure
from siri.models.branding_structure import BrandingStructure
from siri.models.bus_submode import BusSubmode
from siri.models.bus_submodes_of_transport_enumeration import (
    BusSubmodesOfTransportEnumeration,
)
from siri.models.call_cancellation_action_structure import (
    CallCancellationActionStructure,
)
from siri.models.call_status_enumeration import CallStatusEnumeration
from siri.models.cancelled_connection import CancelledConnection
from siri.models.capabilities_request import CapabilitiesRequest
from siri.models.capabilities_request_structure import (
    CapabilitiesRequestStructure,
)
from siri.models.capabilities_response import CapabilitiesResponse
from siri.models.capabilities_response_structure import (
    CapabilitiesResponseStructure,
)
from siri.models.capability_access_control_structure import (
    CapabilityAccessControlStructure,
)
from siri.models.capability_general_interaction_structure import (
    CapabilityGeneralInteractionStructure,
)
from siri.models.capability_not_supported_error import (
    CapabilityNotSupportedError,
)
from siri.models.capability_not_supported_error_structure import (
    CapabilityNotSupportedErrorStructure,
)
from siri.models.capability_ref_structure import CapabilityRefStructure
from siri.models.capability_request_policy_structure import (
    CapabilityRequestPolicyStructure,
)
from siri.models.capability_subscription_policy_structure import (
    CapabilitySubscriptionPolicyStructure,
)
from siri.models.car_park_configuration_enum import CarParkConfigurationEnum
from siri.models.car_park_status_enum import CarParkStatusEnum
from siri.models.car_parks import CarParks
from siri.models.carriageway_enum import CarriagewayEnum
from siri.models.casualties_structure import CasualtiesStructure
from siri.models.catalogue_reference import CatalogueReference
from siri.models.cause import Cause
from siri.models.cause_type_enum import CauseTypeEnum
from siri.models.change_model_enumeration import ChangeModelEnumeration
from siri.models.change_of_journey_timing import ChangeOfJourneyTiming
from siri.models.change_of_journey_timing_type_enumeration import (
    ChangeOfJourneyTimingTypeEnumeration,
)
from siri.models.change_of_stop_point_status import ChangeOfStopPointStatus
from siri.models.changed_flag_enum import ChangedFlagEnum
from siri.models.changed_points import ChangedPoints
from siri.models.check_connection_link_ref import CheckConnectionLinkRef
from siri.models.check_line_ref import CheckLineRef
from siri.models.check_monitoring_ref import CheckMonitoringRef
from siri.models.check_operator_ref import CheckOperatorRef
from siri.models.check_point_process_enumeration import (
    CheckPointProcessEnumeration,
)
from siri.models.check_point_ref_structure import CheckPointRefStructure
from siri.models.check_point_service_enumeration import (
    CheckPointServiceEnumeration,
)
from siri.models.check_point_structure import CheckPointStructure
from siri.models.check_status_answer import CheckStatusAnswer
from siri.models.check_status_payload_group_error_condition import (
    CheckStatusPayloadGroupErrorCondition,
)
from siri.models.check_status_request_1 import CheckStatusRequest1
from siri.models.check_status_request_2 import CheckStatusRequest2
from siri.models.check_status_request_structure import (
    CheckStatusRequestStructure,
)
from siri.models.check_status_response import CheckStatusResponse
from siri.models.check_status_response_body_structure import (
    CheckStatusResponseBodyStructure,
)
from siri.models.check_status_response_structure import (
    CheckStatusResponseStructure,
)
from siri.models.circular_area_structure import CircularAreaStructure
from siri.models.classifier_group_secondary_reasons import (
    ClassifierGroupSecondaryReasons,
)
from siri.models.clear_down_ref_structure import ClearDownRefStructure
from siri.models.closed_time_range_structure import ClosedTimeRangeStructure
from siri.models.closed_timestamp_range_structure import (
    ClosedTimestampRangeStructure,
)
from siri.models.coach_submode import CoachSubmode
from siri.models.coach_submodes_of_transport_enumeration import (
    CoachSubmodesOfTransportEnumeration,
)
from siri.models.code_list_type import CodeListType
from siri.models.code_or_nil_reason_list_type import CodeOrNilReasonListType
from siri.models.code_type import CodeType
from siri.models.code_with_authority_type import CodeWithAuthorityType
from siri.models.comment import Comment
from siri.models.communications_transport_method_enumeration import (
    CommunicationsTransportMethodEnumeration,
)
from siri.models.comparison_operator_enum import ComparisonOperatorEnum
from siri.models.compliance_option_enum import ComplianceOptionEnum
from siri.models.compound_train import CompoundTrain
from siri.models.compound_train_ref import CompoundTrainRef
from siri.models.compound_train_ref_structure import CompoundTrainRefStructure
from siri.models.compound_train_structure import CompoundTrainStructure
from siri.models.compression_method_enumeration import (
    CompressionMethodEnumeration,
)
from siri.models.computation_method_enum import ComputationMethodEnum
from siri.models.condition import Condition
from siri.models.conditions import Conditions
from siri.models.confidentiality_value_enum import ConfidentialityValueEnum
from siri.models.congestion_enumeration import CongestionEnumeration
from siri.models.connecting_journey_filter_structure import (
    ConnectingJourneyFilterStructure,
)
from siri.models.connecting_journey_ref_structure import (
    ConnectingJourneyRefStructure,
)
from siri.models.connecting_time_filter_structure import (
    ConnectingTimeFilterStructure,
)
from siri.models.connection_capability_access_control_structure import (
    ConnectionCapabilityAccessControlStructure,
)
from siri.models.connection_direction_enumeration import (
    ConnectionDirectionEnumeration,
)
from siri.models.connection_link_permission_structure import (
    ConnectionLinkPermissionStructure,
)
from siri.models.connection_link_permissions import ConnectionLinkPermissions
from siri.models.connection_link_ref import ConnectionLinkRef
from siri.models.connection_link_ref_structure import (
    ConnectionLinkRefStructure,
)
from siri.models.connection_links_delivery import ConnectionLinksDelivery
from siri.models.connection_links_delivery_structure import (
    ConnectionLinksDeliveryStructure,
)
from siri.models.connection_links_detail_enumeration import (
    ConnectionLinksDetailEnumeration,
)
from siri.models.connection_links_discovery_answer import (
    ConnectionLinksDiscoveryAnswer,
)
from siri.models.connection_links_discovery_request import (
    ConnectionLinksDiscoveryRequest,
)
from siri.models.connection_links_discovery_request_structure import (
    ConnectionLinksDiscoveryRequestStructure,
)
from siri.models.connection_links_request import ConnectionLinksRequest
from siri.models.connection_monitoring_answer import ConnectionMonitoringAnswer
from siri.models.connection_monitoring_capabilities_request import (
    ConnectionMonitoringCapabilitiesRequest,
)
from siri.models.connection_monitoring_capabilities_response import (
    ConnectionMonitoringCapabilitiesResponse,
)
from siri.models.connection_monitoring_capabilities_response_structure import (
    ConnectionMonitoringCapabilitiesResponseStructure,
)
from siri.models.connection_monitoring_capability_request_policy_structure import (
    ConnectionMonitoringCapabilityRequestPolicyStructure,
)
from siri.models.connection_monitoring_deliveries_structure import (
    ConnectionMonitoringDeliveriesStructure,
)
from siri.models.connection_monitoring_detail_enumeration import (
    ConnectionMonitoringDetailEnumeration,
)
from siri.models.connection_monitoring_distributor_delivery import (
    ConnectionMonitoringDistributorDelivery,
)
from siri.models.connection_monitoring_distributor_delivery_structure import (
    ConnectionMonitoringDistributorDeliveryStructure,
)
from siri.models.connection_monitoring_feeder_delivery import (
    ConnectionMonitoringFeederDelivery,
)
from siri.models.connection_monitoring_feeder_delivery_structure import (
    ConnectionMonitoringFeederDeliveryStructure,
)
from siri.models.connection_monitoring_permissions import (
    ConnectionMonitoringPermissions,
)
from siri.models.connection_monitoring_request_1 import (
    ConnectionMonitoringRequest1,
)
from siri.models.connection_monitoring_request_2 import (
    ConnectionMonitoringRequest2,
)
from siri.models.connection_monitoring_request_structure import (
    ConnectionMonitoringRequestStructure,
)
from siri.models.connection_monitoring_service_capabilities import (
    ConnectionMonitoringServiceCapabilities,
)
from siri.models.connection_monitoring_service_capabilities_structure import (
    ConnectionMonitoringServiceCapabilitiesStructure,
)
from siri.models.connection_monitoring_subscription_request import (
    ConnectionMonitoringSubscriptionRequest,
)
from siri.models.connection_monitoring_subscription_request_structure import (
    ConnectionMonitoringSubscriptionRequestStructure,
)
from siri.models.connection_service_permission_structure import (
    ConnectionServicePermissionStructure,
)
from siri.models.connection_timetable_answer import ConnectionTimetableAnswer
from siri.models.connection_timetable_capabilities_request import (
    ConnectionTimetableCapabilitiesRequest,
)
from siri.models.connection_timetable_capabilities_response import (
    ConnectionTimetableCapabilitiesResponse,
)
from siri.models.connection_timetable_capabilities_response_structure import (
    ConnectionTimetableCapabilitiesResponseStructure,
)
from siri.models.connection_timetable_capability_request_policy_structure import (
    ConnectionTimetableCapabilityRequestPolicyStructure,
)
from siri.models.connection_timetable_deliveries_structure import (
    ConnectionTimetableDeliveriesStructure,
)
from siri.models.connection_timetable_delivery import (
    ConnectionTimetableDelivery,
)
from siri.models.connection_timetable_delivery_structure import (
    ConnectionTimetableDeliveryStructure,
)
from siri.models.connection_timetable_request_1 import (
    ConnectionTimetableRequest1,
)
from siri.models.connection_timetable_request_2 import (
    ConnectionTimetableRequest2,
)
from siri.models.connection_timetable_request_structure import (
    ConnectionTimetableRequestStructure,
)
from siri.models.connection_timetable_service_capabilities import (
    ConnectionTimetableServiceCapabilities,
)
from siri.models.connection_timetable_service_capabilities_structure import (
    ConnectionTimetableServiceCapabilitiesStructure,
)
from siri.models.connection_timetable_subscription_request import (
    ConnectionTimetableSubscriptionRequest,
)
from siri.models.connection_timetable_subscription_structure import (
    ConnectionTimetableSubscriptionStructure,
)
from siri.models.consequence_content_structure import (
    ConsequenceContentStructure,
)
from siri.models.consequence_ref import ConsequenceRef
from siri.models.consequence_ref_structure import ConsequenceRefStructure
from siri.models.construction_work_type_enum import ConstructionWorkTypeEnum
from siri.models.construction_works import ConstructionWorks
from siri.models.consumer_request_endpoint_structure import (
    ConsumerRequestEndpointStructure,
)
from siri.models.consumer_response_endpoint_structure import (
    ConsumerResponseEndpointStructure,
)
from siri.models.content_type_enumeration import ContentTypeEnumeration
from siri.models.content_uri_structure import ContentUriStructure
from siri.models.context_structure import ContextStructure
from siri.models.contextualised_connection_link_structure import (
    ContextualisedConnectionLinkStructure,
)
from siri.models.contextualised_request_structure import (
    ContextualisedRequestStructure,
)
from siri.models.control_action_answer import ControlActionAnswer
from siri.models.control_action_capabilities_request import (
    ControlActionCapabilitiesRequest,
)
from siri.models.control_action_capabilities_response import (
    ControlActionCapabilitiesResponse,
)
from siri.models.control_action_capabilities_response_structure import (
    ControlActionCapabilitiesResponseStructure,
)
from siri.models.control_action_capability_request_policy_structure import (
    ControlActionCapabilityRequestPolicyStructure,
)
from siri.models.control_action_code import ControlActionCode
from siri.models.control_action_deliveries_structure import (
    ControlActionDeliveriesStructure,
)
from siri.models.control_action_delivery import ControlActionDelivery
from siri.models.control_action_delivery_structure import (
    ControlActionDeliveryStructure,
)
from siri.models.control_action_filter_structure import (
    ControlActionFilterStructure,
)
from siri.models.control_action_multiple_request import (
    ControlActionMultipleRequest,
)
from siri.models.control_action_multiple_request_structure import (
    ControlActionMultipleRequestStructure,
)
from siri.models.control_action_payload_group_control_actions import (
    ControlActionPayloadGroupControlActions,
)
from siri.models.control_action_payload_group_driver_messages import (
    ControlActionPayloadGroupDriverMessages,
)
from siri.models.control_action_payload_group_groups_of_control_actions import (
    ControlActionPayloadGroupGroupsOfControlActions,
)
from siri.models.control_action_payload_group_revoked_control_actions import (
    ControlActionPayloadGroupRevokedControlActions,
)
from siri.models.control_action_payload_group_vehicle_detectings import (
    ControlActionPayloadGroupVehicleDetectings,
)
from siri.models.control_action_permissions import ControlActionPermissions
from siri.models.control_action_reason import ControlActionReason
from siri.models.control_action_reason_category import (
    ControlActionReasonCategory,
)
from siri.models.control_action_ref import ControlActionRef
from siri.models.control_action_ref_structure import ControlActionRefStructure
from siri.models.control_action_request_1 import ControlActionRequest1
from siri.models.control_action_request_2 import ControlActionRequest2
from siri.models.control_action_request_structure import (
    ControlActionRequestStructure,
)
from siri.models.control_action_service_capabilities import (
    ControlActionServiceCapabilities,
)
from siri.models.control_action_service_capabilities_structure import (
    ControlActionServiceCapabilitiesStructure,
)
from siri.models.control_action_service_permission_structure import (
    ControlActionServicePermissionStructure,
)
from siri.models.control_action_structure import ControlActionStructure
from siri.models.control_action_subscription_request import (
    ControlActionSubscriptionRequest,
)
from siri.models.control_action_subscription_structure import (
    ControlActionSubscriptionStructure,
)
from siri.models.control_action_topic_group_lines import (
    ControlActionTopicGroupLines,
)
from siri.models.control_action_version import ControlActionVersion
from siri.models.coordinates_structure import CoordinatesStructure
from siri.models.coordinates_type import CoordinatesType
from siri.models.counted_feature_unit_enumeration import (
    CountedFeatureUnitEnumeration,
)
from siri.models.counting_trend_enumeration import CountingTrendEnumeration
from siri.models.counting_type_enumeration import CountingTypeEnumeration
from siri.models.country_enum import CountryEnum
from siri.models.country_ref_structure import CountryRefStructure
from siri.models.course_of_journey_ref_structure import (
    CourseOfJourneyRefStructure,
)
from siri.models.curve_array_property_type import CurveArrayPropertyType
from siri.models.curve_property import CurveProperty
from siri.models.curve_property_type import CurvePropertyType
from siri.models.d2_logical_model import D2LogicalModel
from siri.models.d2_logical_model_1 import D2LogicalModel1
from siri.models.dangerous_goods_regulations_enum import (
    DangerousGoodsRegulationsEnum,
)
from siri.models.data_frame_ref_structure import DataFrameRefStructure
from siri.models.data_managed_object_structure import (
    DataManagedObjectStructure,
)
from siri.models.data_name_spaces_structure import DataNameSpacesStructure
from siri.models.data_ready_acknowledgement import DataReadyAcknowledgement
from siri.models.data_ready_notification import DataReadyNotification
from siri.models.data_ready_request_structure import DataReadyRequestStructure
from siri.models.data_ready_response_structure import (
    DataReadyResponseStructure,
)
from siri.models.data_received_acknowledgement import (
    DataReceivedAcknowledgement,
)
from siri.models.data_received_payload_group_error_condition import (
    DataReceivedPayloadGroupErrorCondition,
)
from siri.models.data_received_response_structure import (
    DataReceivedResponseStructure,
)
from siri.models.data_supply_answer import DataSupplyAnswer
from siri.models.data_supply_request_1 import DataSupplyRequest1
from siri.models.data_supply_request_2 import DataSupplyRequest2
from siri.models.data_supply_request_body_structure import (
    DataSupplyRequestBodyStructure,
)
from siri.models.data_supply_request_structure import (
    DataSupplyRequestStructure,
)
from siri.models.dated_call import DatedCall
from siri.models.dated_call_ref import DatedCallRef
from siri.models.dated_call_structure import DatedCallStructure
from siri.models.dated_journey_part_info_structure import (
    DatedJourneyPartInfoStructure,
)
from siri.models.dated_timetable_version_frame import (
    DatedTimetableVersionFrame,
)
from siri.models.dated_timetable_version_frame_structure import (
    DatedTimetableVersionFrameStructure,
)
from siri.models.dated_train_operational_info_group_journey_parts import (
    DatedTrainOperationalInfoGroupJourneyParts,
)
from siri.models.dated_train_operational_info_group_train_numbers import (
    DatedTrainOperationalInfoGroupTrainNumbers,
)
from siri.models.dated_vehicle_journey import DatedVehicleJourney
from siri.models.dated_vehicle_journey_indirect_ref_structure import (
    DatedVehicleJourneyIndirectRefStructure,
)
from siri.models.dated_vehicle_journey_ref import DatedVehicleJourneyRef
from siri.models.dated_vehicle_journey_ref_structure import (
    DatedVehicleJourneyRefStructure,
)
from siri.models.dated_vehicle_journey_structure import (
    DatedVehicleJourneyStructure,
)
from siri.models.datex_pictogram_enum import DatexPictogramEnum
from siri.models.day_enum import DayEnum
from siri.models.day_type import DayType
from siri.models.day_type_enumeration import DayTypeEnumeration
from siri.models.day_week_month import DayWeekMonth
from siri.models.days_of_week_enumerationx import DaysOfWeekEnumerationx
from siri.models.default_code_space import DefaultCodeSpace
from siri.models.defaulted_text_structure import DefaultedTextStructure
from siri.models.delay_band_enum import DelayBandEnum
from siri.models.delay_band_enumeration import DelayBandEnumeration
from siri.models.delays import Delays
from siri.models.delays_structure import DelaysStructure
from siri.models.delays_type_enum import DelaysTypeEnum
from siri.models.delete_subscription_answer import DeleteSubscriptionAnswer
from siri.models.delete_subscription_request import DeleteSubscriptionRequest
from siri.models.delivery_method_enumeration import DeliveryMethodEnumeration
from siri.models.delivery_variant_structure import DeliveryVariantStructure
from siri.models.deny_reason_enum import DenyReasonEnum
from siri.models.departure_boarding_activity import DepartureBoardingActivity
from siri.models.departure_boarding_activity_enumeration import (
    DepartureBoardingActivityEnumeration,
)
from siri.models.departure_cancellation_reason import (
    DepartureCancellationReason,
)
from siri.models.departure_formation_assignment import (
    DepartureFormationAssignment,
)
from siri.models.departure_operator_refs import DepartureOperatorRefs
from siri.models.departure_orientation_relative_to_quay import (
    DepartureOrientationRelativeToQuay,
)
from siri.models.departure_platform_name import DeparturePlatformName
from siri.models.departure_proximity_text import DepartureProximityText
from siri.models.departure_status import DepartureStatus
from siri.models.description_content_structure import (
    DescriptionContentStructure,
)
from siri.models.description_group_images import DescriptionGroupImages
from siri.models.description_group_info_links import DescriptionGroupInfoLinks
from siri.models.description_reference import DescriptionReference
from siri.models.destination import Destination
from siri.models.destination_abstract import DestinationAbstract
from siri.models.destination_name import DestinationName
from siri.models.destination_ref import DestinationRef
from siri.models.destination_ref_structure import DestinationRefStructure
from siri.models.destination_structure import DestinationStructure
from siri.models.direct_position_list_type import DirectPositionListType
from siri.models.direct_position_type import DirectPositionType
from siri.models.direction import Direction
from siri.models.direction_compass_enum import DirectionCompassEnum
from siri.models.direction_enum import DirectionEnum
from siri.models.direction_ref_structure import DirectionRefStructure
from siri.models.direction_structure import DirectionStructure
from siri.models.distributor_departure_cancellation_structure import (
    DistributorDepartureCancellationStructure,
)
from siri.models.distributor_departure_stop_ref import (
    DistributorDepartureStopRef,
)
from siri.models.distributor_ref import DistributorRef
from siri.models.distributor_stop_order import DistributorStopOrder
from siri.models.distributor_visit_number import DistributorVisitNumber
from siri.models.disturbance_activity import DisturbanceActivity
from siri.models.disturbance_activity_type_enum import (
    DisturbanceActivityTypeEnum,
)
from siri.models.driver_message_structure import DriverMessageStructure
from siri.models.driver_ref_structure import DriverRefStructure
from siri.models.driving_condition_type_enum import DrivingConditionTypeEnum
from siri.models.duration_content_structure import DurationContentStructure
from siri.models.easements_structure import EasementsStructure
from siri.models.elaborated_data import ElaboratedData
from siri.models.elaborated_data_publication import ElaboratedDataPublication
from siri.models.empty_type import EmptyType
from siri.models.encumbrance_enumeration import EncumbranceEnumeration
from siri.models.end_time_precision_enumeration import (
    EndTimePrecisionEnumeration,
)
from siri.models.end_time_status_enumeration import EndTimeStatusEnumeration
from siri.models.endpoint_denied_access_error import EndpointDeniedAccessError
from siri.models.endpoint_denied_access_structure import (
    EndpointDeniedAccessStructure,
)
from siri.models.endpoint_not_available_access_error import (
    EndpointNotAvailableAccessError,
)
from siri.models.endpoint_not_available_access_structure import (
    EndpointNotAvailableAccessStructure,
)
from siri.models.entrance_to_vehicle_ref import EntranceToVehicleRef
from siri.models.entrance_to_vehicle_ref_structure import (
    EntranceToVehicleRefStructure,
)
from siri.models.entry_qualifier_structure import EntryQualifierStructure
from siri.models.envelope import Envelope
from siri.models.envelope_type import EnvelopeType
from siri.models.environment_reason import EnvironmentReason
from siri.models.environment_sub_reason import EnvironmentSubReason
from siri.models.environmental_obstruction import EnvironmentalObstruction
from siri.models.environmental_obstruction_type_enum import (
    EnvironmentalObstructionTypeEnum,
)
from siri.models.equipment_availability_structure import (
    EquipmentAvailabilityStructure,
)
from siri.models.equipment_or_system_fault import EquipmentOrSystemFault
from siri.models.equipment_or_system_fault_type_enum import (
    EquipmentOrSystemFaultTypeEnum,
)
from siri.models.equipment_or_system_type_enum import EquipmentOrSystemTypeEnum
from siri.models.equipment_reason import EquipmentReason
from siri.models.equipment_ref_structure import EquipmentRefStructure
from siri.models.equipment_status_enumeration import EquipmentStatusEnumeration
from siri.models.equipment_sub_reason import EquipmentSubReason
from siri.models.equipment_type_ref_structure import EquipmentTypeRefStructure
from siri.models.error_code import ErrorCode
from siri.models.error_code_structure import ErrorCodeStructure
from siri.models.error_condition import ErrorCondition
from siri.models.error_condition_element import ErrorConditionElement
from siri.models.error_condition_element_structure import (
    ErrorConditionElementStructure,
)
from siri.models.error_condition_structure import ErrorConditionStructure
from siri.models.error_description_structure import ErrorDescriptionStructure
from siri.models.escalator_free_access import EscalatorFreeAccess
from siri.models.estimated_call import EstimatedCall
from siri.models.estimated_call_structure import EstimatedCallStructure
from siri.models.estimated_service_journey_interchange import (
    EstimatedServiceJourneyInterchange,
)
from siri.models.estimated_service_journey_interchange_structure import (
    EstimatedServiceJourneyInterchangeStructure,
)
from siri.models.estimated_timetable_answer import EstimatedTimetableAnswer
from siri.models.estimated_timetable_capabilities_request import (
    EstimatedTimetableCapabilitiesRequest,
)
from siri.models.estimated_timetable_capabilities_response import (
    EstimatedTimetableCapabilitiesResponse,
)
from siri.models.estimated_timetable_capabilities_response_structure import (
    EstimatedTimetableCapabilitiesResponseStructure,
)
from siri.models.estimated_timetable_capability_request_policy_structure import (
    EstimatedTimetableCapabilityRequestPolicyStructure,
)
from siri.models.estimated_timetable_deliveries_structure import (
    EstimatedTimetableDeliveriesStructure,
)
from siri.models.estimated_timetable_delivery import EstimatedTimetableDelivery
from siri.models.estimated_timetable_delivery_structure import (
    EstimatedTimetableDeliveryStructure,
)
from siri.models.estimated_timetable_detail_enumeration import (
    EstimatedTimetableDetailEnumeration,
)
from siri.models.estimated_timetable_permissions import (
    EstimatedTimetablePermissions,
)
from siri.models.estimated_timetable_request_1 import (
    EstimatedTimetableRequest1,
)
from siri.models.estimated_timetable_request_2 import (
    EstimatedTimetableRequest2,
)
from siri.models.estimated_timetable_request_structure import (
    EstimatedTimetableRequestStructure,
)
from siri.models.estimated_timetable_service_capabilities import (
    EstimatedTimetableServiceCapabilities,
)
from siri.models.estimated_timetable_service_capabilities_structure import (
    EstimatedTimetableServiceCapabilitiesStructure,
)
from siri.models.estimated_timetable_subscription_request import (
    EstimatedTimetableSubscriptionRequest,
)
from siri.models.estimated_timetable_subscription_structure import (
    EstimatedTimetableSubscriptionStructure,
)
from siri.models.estimated_timetable_topic_group_lines import (
    EstimatedTimetableTopicGroupLines,
)
from siri.models.estimated_vehicle_journey import EstimatedVehicleJourney
from siri.models.estimated_vehicle_journey_structure import (
    EstimatedVehicleJourneyStructure,
)
from siri.models.estimated_version_frame_structure import (
    EstimatedVersionFrameStructure,
)
from siri.models.exchange import Exchange
from siri.models.expected_arrival_time import ExpectedArrivalTime
from siri.models.expected_departure_capacities import (
    ExpectedDepartureCapacities,
)
from siri.models.expected_departure_occupancy import ExpectedDepartureOccupancy
from siri.models.expected_departure_time import ExpectedDepartureTime
from siri.models.expected_headway_interval import ExpectedHeadwayInterval
from siri.models.expected_latest_passenger_access_time import (
    ExpectedLatestPassengerAccessTime,
)
from siri.models.extension_type import ExtensionType
from siri.models.extensions_1 import Extensions1
from siri.models.extensions_2 import Extensions2
from siri.models.extensions_structure import ExtensionsStructure
from siri.models.exterior import Exterior
from siri.models.external_referencing import ExternalReferencing
from siri.models.extra_call import ExtraCall
from siri.models.extra_connection import ExtraConnection
from siri.models.extra_interchange import ExtraInterchange
from siri.models.facility_accessibility_group_limitations import (
    FacilityAccessibilityGroupLimitations,
)
from siri.models.facility_accessibility_group_suitabilities import (
    FacilityAccessibilityGroupSuitabilities,
)
from siri.models.facility_category_enumeration import (
    FacilityCategoryEnumeration,
)
from siri.models.facility_change_element import FacilityChangeElement
from siri.models.facility_change_structure import FacilityChangeStructure
from siri.models.facility_condition import FacilityCondition
from siri.models.facility_condition_element import FacilityConditionElement
from siri.models.facility_condition_structure import FacilityConditionStructure
from siri.models.facility_delivery import FacilityDelivery
from siri.models.facility_delivery_structure import FacilityDeliveryStructure
from siri.models.facility_detail_enumeration import FacilityDetailEnumeration
from siri.models.facility_location_structure import FacilityLocationStructure
from siri.models.facility_monitoring_answer import FacilityMonitoringAnswer
from siri.models.facility_monitoring_capabilities_request import (
    FacilityMonitoringCapabilitiesRequest,
)
from siri.models.facility_monitoring_capabilities_response import (
    FacilityMonitoringCapabilitiesResponse,
)
from siri.models.facility_monitoring_capabilities_response_structure import (
    FacilityMonitoringCapabilitiesResponseStructure,
)
from siri.models.facility_monitoring_deliveries_structure import (
    FacilityMonitoringDeliveriesStructure,
)
from siri.models.facility_monitoring_delivery import FacilityMonitoringDelivery
from siri.models.facility_monitoring_delivery_structure import (
    FacilityMonitoringDeliveryStructure,
)
from siri.models.facility_monitoring_permissions import (
    FacilityMonitoringPermissions,
)
from siri.models.facility_monitoring_request_1 import (
    FacilityMonitoringRequest1,
)
from siri.models.facility_monitoring_request_2 import (
    FacilityMonitoringRequest2,
)
from siri.models.facility_monitoring_request_structure import (
    FacilityMonitoringRequestStructure,
)
from siri.models.facility_monitoring_service_capabilities import (
    FacilityMonitoringServiceCapabilities,
)
from siri.models.facility_monitoring_service_capabilities_structure import (
    FacilityMonitoringServiceCapabilitiesStructure,
)
from siri.models.facility_monitoring_service_permission_structure import (
    FacilityMonitoringServicePermissionStructure,
)
from siri.models.facility_monitoring_subscription_request import (
    FacilityMonitoringSubscriptionRequest,
)
from siri.models.facility_monitoring_subscription_structure import (
    FacilityMonitoringSubscriptionStructure,
)
from siri.models.facility_ref import FacilityRef
from siri.models.facility_ref_structure import FacilityRefStructure
from siri.models.facility_request import FacilityRequest
from siri.models.facility_request_structure import FacilityRequestStructure
from siri.models.facility_status_enumeration import FacilityStatusEnumeration
from siri.models.facility_status_structure import FacilityStatusStructure
from siri.models.facility_structure import FacilityStructure
from siri.models.fare_class import FareClass
from siri.models.fare_class_enumeration import FareClassEnumeration
from siri.models.fare_class_facility import FareClassFacility
from siri.models.fare_class_facility_enumeration import (
    FareClassFacilityEnumeration,
)
from siri.models.fare_classes import FareClasses
from siri.models.feature_id_ref_structure import FeatureIdRefStructure
from siri.models.feature_ref import FeatureRef
from siri.models.feature_ref_structure_1 import FeatureRefStructure1
from siri.models.feature_ref_structure_2 import FeatureRefStructure2
from siri.models.feeder_arrival_stop_ref import FeederArrivalStopRef
from siri.models.feeder_item import FeederItem
from siri.models.feeder_ref import FeederRef
from siri.models.feeder_stop_order import FeederStopOrder
from siri.models.feeder_visit_number import FeederVisitNumber
from siri.models.filter_by_connection_link_ref import FilterByConnectionLinkRef
from siri.models.filter_by_destination import FilterByDestination
from siri.models.filter_by_direction_ref import FilterByDirectionRef
from siri.models.filter_by_facility_ref import FilterByFacilityRef
from siri.models.filter_by_interchange_ref import FilterByInterchangeRef
from siri.models.filter_by_line_ref import FilterByLineRef
from siri.models.filter_by_monitoring_ref import FilterByMonitoringRef
from siri.models.filter_by_operator_ref import FilterByOperatorRef
from siri.models.filter_by_product_category_ref import (
    FilterByProductCategoryRef,
)
from siri.models.filter_by_stop_point_ref import FilterByStopPointRef
from siri.models.filter_by_validity_period import FilterByValidityPeriod
from siri.models.filter_by_vehicle_journey_ref import FilterByVehicleJourneyRef
from siri.models.filter_by_vehicle_mode import FilterByVehicleMode
from siri.models.filter_by_vehicle_ref import FilterByVehicleRef
from siri.models.filter_exit_management import FilterExitManagement
from siri.models.filter_reference import FilterReference
from siri.models.first_or_last_journey import FirstOrLastJourney
from siri.models.first_or_last_journey_enumeration import (
    FirstOrLastJourneyEnumeration,
)
from siri.models.flexible_area_ref_structure import FlexibleAreaRefStructure
from siri.models.flexible_area_structure import FlexibleAreaStructure
from siri.models.flexible_journey_activation import FlexibleJourneyActivation
from siri.models.formation_assignment_structure import (
    FormationAssignmentStructure,
)
from siri.models.formation_change_enumeration import FormationChangeEnumeration
from siri.models.formation_condition import FormationCondition
from siri.models.formation_condition_structure import (
    FormationConditionStructure,
)
from siri.models.formation_status_structure import FormationStatusStructure
from siri.models.framed_vehicle_journey_ref_structure import (
    FramedVehicleJourneyRefStructure,
)
from siri.models.from_service_journey_interchange_structure import (
    FromServiceJourneyInterchangeStructure,
)
from siri.models.fuel_type_enum import FuelTypeEnum
from siri.models.funicular_submode import FunicularSubmode
from siri.models.funicular_submodes_of_transport_enumeration import (
    FunicularSubmodesOfTransportEnumeration,
)
from siri.models.general_instruction_to_road_users import (
    GeneralInstructionToRoadUsers,
)
from siri.models.general_instruction_to_road_users_type_enum import (
    GeneralInstructionToRoadUsersTypeEnum,
)
from siri.models.general_message import GeneralMessage
from siri.models.general_message_answer import GeneralMessageAnswer
from siri.models.general_message_cancellation import GeneralMessageCancellation
from siri.models.general_message_capabilities_request import (
    GeneralMessageCapabilitiesRequest,
)
from siri.models.general_message_capabilities_response import (
    GeneralMessageCapabilitiesResponse,
)
from siri.models.general_message_capabilities_response_structure import (
    GeneralMessageCapabilitiesResponseStructure,
)
from siri.models.general_message_capability_access_control_structure import (
    GeneralMessageCapabilityAccessControlStructure,
)
from siri.models.general_message_deliveries_structure import (
    GeneralMessageDeliveriesStructure,
)
from siri.models.general_message_delivery import GeneralMessageDelivery
from siri.models.general_message_delivery_structure import (
    GeneralMessageDeliveryStructure,
)
from siri.models.general_message_permissions import GeneralMessagePermissions
from siri.models.general_message_request_1 import GeneralMessageRequest1
from siri.models.general_message_request_2 import GeneralMessageRequest2
from siri.models.general_message_request_structure import (
    GeneralMessageRequestStructure,
)
from siri.models.general_message_service_capabilities import (
    GeneralMessageServiceCapabilities,
)
from siri.models.general_message_service_capabilities_structure import (
    GeneralMessageServiceCapabilitiesStructure,
)
from siri.models.general_message_service_permission_structure import (
    GeneralMessageServicePermissionStructure,
)
from siri.models.general_message_subscription_request import (
    GeneralMessageSubscriptionRequest,
)
from siri.models.general_message_subscription_structure import (
    GeneralMessageSubscriptionStructure,
)
from siri.models.general_network_management import GeneralNetworkManagement
from siri.models.general_network_management_type_enum import (
    GeneralNetworkManagementTypeEnum,
)
from siri.models.general_obstruction import GeneralObstruction
from siri.models.generic_publication import GenericPublication
from siri.models.generic_situation_record import GenericSituationRecord
from siri.models.geometric_primitive_property_type import (
    GeometricPrimitivePropertyType,
)
from siri.models.geometry_array_property_type import GeometryArrayPropertyType
from siri.models.geometry_property_type import GeometryPropertyType
from siri.models.get_capabilities_answer import GetCapabilitiesAnswer
from siri.models.get_capabilities_request import GetCapabilitiesRequest
from siri.models.gml_profile_schema import GmlProfileSchema
from siri.models.gross_weight_characteristic import GrossWeightCharacteristic
from siri.models.group_of_lines_ref_structure import GroupOfLinesRefStructure
from siri.models.group_of_locations import GroupOfLocations
from siri.models.group_of_locations_by_reference import (
    GroupOfLocationsByReference,
)
from siri.models.group_of_non_ordered_locations import (
    GroupOfNonOrderedLocations,
)
from siri.models.group_of_people_involved import GroupOfPeopleInvolved
from siri.models.group_of_vehicles_involved import GroupOfVehiclesInvolved
from siri.models.group_reservation_structure import GroupReservationStructure
from siri.models.guide_dog_access import GuideDogAccess
from siri.models.half_open_time_range_structure_1 import (
    HalfOpenTimeRangeStructure1,
)
from siri.models.half_open_time_range_structure_2 import (
    HalfOpenTimeRangeStructure2,
)
from siri.models.half_open_timestamp_input_range_structure import (
    HalfOpenTimestampInputRangeStructure,
)
from siri.models.half_open_timestamp_output_range_structure import (
    HalfOpenTimestampOutputRangeStructure,
)
from siri.models.hazardous_materials import HazardousMaterials
from siri.models.header_information import HeaderInformation
from siri.models.heartbeat_notification import HeartbeatNotification
from siri.models.heartbeat_notification_structure import (
    HeartbeatNotificationStructure,
)
from siri.models.heaviest_axle_weight_characteristic import (
    HeaviestAxleWeightCharacteristic,
)
from siri.models.height_characteristic import HeightCharacteristic
from siri.models.hire_facility import HireFacility
from siri.models.hire_facility_enumeration import HireFacilityEnumeration
from siri.models.holiday_type_enumerationx import HolidayTypeEnumerationx
from siri.models.humidity import Humidity
from siri.models.humidity_information import HumidityInformation
from siri.models.iana_country_tld_enumeration import IanaCountryTldEnumeration
from siri.models.identifier import Identifier
from siri.models.image_content_enumeration import ImageContentEnumeration
from siri.models.image_structure import ImageStructure
from siri.models.impact import Impact
from siri.models.include_interchanges import IncludeInterchanges
from siri.models.include_journey_relations import IncludeJourneyRelations
from siri.models.include_train_formations import IncludeTrainFormations
from siri.models.include_translations import IncludeTranslations
from siri.models.included_situation_exchange_delivery import (
    IncludedSituationExchangeDelivery,
)
from siri.models.individual_vehicle_measurements import (
    IndividualVehicleMeasurements,
)
from siri.models.info_channel import InfoChannel
from siri.models.info_channel_delivery import InfoChannelDelivery
from siri.models.info_channel_delivery_structure import (
    InfoChannelDeliveryStructure,
)
from siri.models.info_channel_discovery_request_structure import (
    InfoChannelDiscoveryRequestStructure,
)
from siri.models.info_channel_permission_structure import (
    InfoChannelPermissionStructure,
)
from siri.models.info_channel_ref_structure import InfoChannelRefStructure
from siri.models.info_channel_request import InfoChannelRequest
from siri.models.info_channel_structure import InfoChannelStructure
from siri.models.info_link import InfoLink
from siri.models.info_link_structure_1 import InfoLinkStructure1
from siri.models.info_link_structure_2 import InfoLinkStructure2
from siri.models.info_links_structure import InfoLinksStructure
from siri.models.info_message_cancellation_structure import (
    InfoMessageCancellationStructure,
)
from siri.models.info_message_ref_structure import InfoMessageRefStructure
from siri.models.info_message_structure import InfoMessageStructure
from siri.models.information_status_enum import InformationStatusEnum
from siri.models.infrastructure_damage_obstruction import (
    InfrastructureDamageObstruction,
)
from siri.models.infrastructure_damage_type_enum import (
    InfrastructureDamageTypeEnum,
)
from siri.models.injury_status_type_enum import InjuryStatusTypeEnum
from siri.models.inline_property_type import InlinePropertyType
from siri.models.installed_equipment_structure import (
    InstalledEquipmentStructure,
)
from siri.models.interchange_code import InterchangeCode
from siri.models.interchange_journey_structure import (
    InterchangeJourneyStructure,
)
from siri.models.interchange_ref import InterchangeRef
from siri.models.interchange_ref_structure import InterchangeRefStructure
from siri.models.interchange_status_enumeration import (
    InterchangeStatusEnumeration,
)
from siri.models.interchange_status_type import InterchangeStatusType
from siri.models.interior import Interior
from siri.models.international_identifier import InternationalIdentifier
from siri.models.invalid_data_references_error import (
    InvalidDataReferencesError,
)
from siri.models.invalid_data_references_error_structure import (
    InvalidDataReferencesErrorStructure,
)
from siri.models.involvement_roles_enum import InvolvementRolesEnum
from siri.models.item_ref_structure import ItemRefStructure
from siri.models.itinerary import Itinerary
from siri.models.journey_cancellation import JourneyCancellation
from siri.models.journey_creation import JourneyCreation
from siri.models.journey_end_structure import JourneyEndStructure
from siri.models.journey_formation_group_compound_trains import (
    JourneyFormationGroupCompoundTrains,
)
from siri.models.journey_formation_group_train_elements import (
    JourneyFormationGroupTrainElements,
)
from siri.models.journey_formation_group_trains import (
    JourneyFormationGroupTrains,
)
from siri.models.journey_note import JourneyNote
from siri.models.journey_part_info_structure import JourneyPartInfoStructure
from siri.models.journey_part_ref_structure import JourneyPartRefStructure
from siri.models.journey_pattern_modification import JourneyPatternModification
from siri.models.journey_pattern_ref import JourneyPatternRef
from siri.models.journey_pattern_ref_structure import (
    JourneyPatternRefStructure,
)
from siri.models.journey_place_ref_structure import JourneyPlaceRefStructure
from siri.models.journey_relation_info_group_journey_parts import (
    JourneyRelationInfoGroupJourneyParts,
)
from siri.models.journey_relation_structure import JourneyRelationStructure
from siri.models.journey_relation_type_enumeration import (
    JourneyRelationTypeEnumeration,
)
from siri.models.journey_relations_structure import JourneyRelationsStructure
from siri.models.journey_start_structure import JourneyStartStructure
from siri.models.key_list import KeyList
from siri.models.key_list_structure import KeyListStructure
from siri.models.key_value_structure import KeyValueStructure
from siri.models.lane_enum import LaneEnum
from siri.models.lang_value import LangValue
from siri.models.length_characteristic import LengthCharacteristic
from siri.models.level_ref_structure import LevelRefStructure
from siri.models.life_cycle_management import LifeCycleManagement
from siri.models.lift_free_access import LiftFreeAccess
from siri.models.limitation_ref_structure import LimitationRefStructure
from siri.models.line_direction_structure import LineDirectionStructure
from siri.models.line_permission_structure import LinePermissionStructure
from siri.models.line_permissions import LinePermissions
from siri.models.line_ref import LineRef
from siri.models.line_ref_structure import LineRefStructure
from siri.models.line_shape_structure import LineShapeStructure
from siri.models.line_string import LineString
from siri.models.line_string_type import LineStringType
from siri.models.linear import Linear
from siri.models.linear_ring import LinearRing
from siri.models.linear_ring_property_type import LinearRingPropertyType
from siri.models.linear_ring_type import LinearRingType
from siri.models.linear_traffic_view import LinearTrafficView
from siri.models.lines_delivery import LinesDelivery
from siri.models.lines_delivery_structure import LinesDeliveryStructure
from siri.models.lines_detail_enumeration import LinesDetailEnumeration
from siri.models.lines_discovery_answer import LinesDiscoveryAnswer
from siri.models.lines_discovery_request import LinesDiscoveryRequest
from siri.models.lines_discovery_request_structure import (
    LinesDiscoveryRequestStructure,
)
from siri.models.lines_request import LinesRequest
from siri.models.link_content_enumeration import LinkContentEnumeration
from siri.models.link_projection import LinkProjection
from siri.models.link_projection_structure import LinkProjectionStructure
from siri.models.load_type_enum import LoadTypeEnum
from siri.models.local_service import LocalService
from siri.models.local_service_group_feature_refs import (
    LocalServiceGroupFeatureRefs,
)
from siri.models.local_service_structure import LocalServiceStructure
from siri.models.location import Location
from siri.models.location_by_reference import LocationByReference
from siri.models.location_characteristics_override import (
    LocationCharacteristicsOverride,
)
from siri.models.location_descriptor_enum import LocationDescriptorEnum
from siri.models.location_structure import LocationStructure
from siri.models.luggage_facility import LuggageFacility
from siri.models.luggage_facility_enumeration import LuggageFacilityEnumeration
from siri.models.maintenance_vehicle_actions_enum import (
    MaintenanceVehicleActionsEnum,
)
from siri.models.maintenance_vehicles import MaintenanceVehicles
from siri.models.maintenance_works import MaintenanceWorks
from siri.models.managed_cause import ManagedCause
from siri.models.management import Management
from siri.models.manual_action import ManualAction
from siri.models.manual_action_structure import ManualActionStructure
from siri.models.matrix_fault_enum import MatrixFaultEnum
from siri.models.matrix_sign_setting import MatrixSignSetting
from siri.models.measure_list_type import MeasureListType
from siri.models.measure_or_nil_reason_list_type import (
    MeasureOrNilReasonListType,
)
from siri.models.measure_type import MeasureType
from siri.models.measured_data_publication import MeasuredDataPublication
from siri.models.measured_or_derived_data_type_enum import (
    MeasuredOrDerivedDataTypeEnum,
)
from siri.models.measured_value import MeasuredValue
from siri.models.measurement_site_record import MeasurementSiteRecord
from siri.models.measurement_site_table import MeasurementSiteTable
from siri.models.measurement_site_table_publication import (
    MeasurementSiteTablePublication,
)
from siri.models.measurement_specific_characteristics import (
    MeasurementSpecificCharacteristics,
)
from siri.models.medical_need_enumeration import MedicalNeedEnumeration
from siri.models.message_qualifier_structure import MessageQualifierStructure
from siri.models.message_ref_structure import MessageRefStructure
from siri.models.metro_submode import MetroSubmode
from siri.models.metro_submodes_of_transport_enumeration import (
    MetroSubmodesOfTransportEnumeration,
)
from siri.models.middle_call_structure import MiddleCallStructure
from siri.models.miscellaneous_reason import MiscellaneousReason
from siri.models.miscellaneous_sub_reason import MiscellaneousSubReason
from siri.models.mobility import Mobility
from siri.models.mobility_disruption_structure import (
    MobilityDisruptionStructure,
)
from siri.models.mobility_enum import MobilityEnum
from siri.models.mobility_enumeration import MobilityEnumeration
from siri.models.mobility_facility import MobilityFacility
from siri.models.mobility_facility_enumeration import (
    MobilityFacilityEnumeration,
)
from siri.models.modes_structure import ModesStructure
from siri.models.modification_enumeration import ModificationEnumeration
from siri.models.modified_connection import ModifiedConnection
from siri.models.modified_point_in_journey_pattern import (
    ModifiedPointInJourneyPattern,
)
from siri.models.monitored_call_structure import MonitoredCallStructure
from siri.models.monitored_counting_structure import MonitoredCountingStructure
from siri.models.monitored_feeder_arrival import MonitoredFeederArrival
from siri.models.monitored_feeder_arrival_cancellation import (
    MonitoredFeederArrivalCancellation,
)
from siri.models.monitored_feeder_arrival_cancellation_structure import (
    MonitoredFeederArrivalCancellationStructure,
)
from siri.models.monitored_feeder_arrival_structure import (
    MonitoredFeederArrivalStructure,
)
from siri.models.monitored_stop_visit import MonitoredStopVisit
from siri.models.monitored_stop_visit_cancellation import (
    MonitoredStopVisitCancellation,
)
from siri.models.monitored_stop_visit_cancellation_structure import (
    MonitoredStopVisitCancellationStructure,
)
from siri.models.monitored_stop_visit_structure import (
    MonitoredStopVisitStructure,
)
from siri.models.monitored_vehicle_journey_structure import (
    MonitoredVehicleJourneyStructure,
)
from siri.models.monitoring_capability_access_control_structure import (
    MonitoringCapabilityAccessControlStructure,
)
from siri.models.monitoring_information_structure import (
    MonitoringInformationStructure,
)
from siri.models.monitoring_ref_structure import MonitoringRefStructure
from siri.models.monitoring_type_enumeration import MonitoringTypeEnumeration
from siri.models.monitoring_validity_condition_structure import (
    MonitoringValidityConditionStructure,
)
from siri.models.month_of_year_enum import MonthOfYearEnum
from siri.models.multilingual_string import MultilingualString
from siri.models.multilingual_string_value import MultilingualStringValue
from siri.models.name import Name
from siri.models.namespace_type_ref_structure import NamespaceTypeRefStructure
from siri.models.natural_language_place_name_structure import (
    NaturalLanguagePlaceNameStructure,
)
from siri.models.natural_language_string_structure import (
    NaturalLanguageStringStructure,
)
from siri.models.navigation_path_ref import NavigationPathRef
from siri.models.navigation_path_ref_structure import (
    NavigationPathRefStructure,
)
from siri.models.network_context_structure import NetworkContextStructure
from siri.models.network_location import NetworkLocation
from siri.models.network_management import NetworkManagement
from siri.models.network_ref_structure import NetworkRefStructure
from siri.models.network_structure import NetworkStructure
from siri.models.nil_reason_enumeration_value import NilReasonEnumerationValue
from siri.models.no_info_for_topic_error import NoInfoForTopicError
from siri.models.no_info_for_topic_error_structure import (
    NoInfoForTopicErrorStructure,
)
from siri.models.non_managed_cause import NonManagedCause
from siri.models.non_road_event_information import NonRoadEventInformation
from siri.models.non_weather_related_road_condition_type_enum import (
    NonWeatherRelatedRoadConditionTypeEnum,
)
from siri.models.non_weather_related_road_conditions import (
    NonWeatherRelatedRoadConditions,
)
from siri.models.note_structure import NoteStructure
from siri.models.notify_by_email_action import NotifyByEmailAction
from siri.models.notify_by_email_action_structure import (
    NotifyByEmailActionStructure,
)
from siri.models.notify_by_pager_action import NotifyByPagerAction
from siri.models.notify_by_pager_action_structure import (
    NotifyByPagerActionStructure,
)
from siri.models.notify_by_sms_action import NotifyBySmsAction
from siri.models.notify_by_sms_action_structure import (
    NotifyBySmsActionStructure,
)
from siri.models.notify_user_action import NotifyUserAction
from siri.models.notify_user_action_structure import NotifyUserActionStructure
from siri.models.nuisance_facility import NuisanceFacility
from siri.models.nuisance_facility_enumeration import (
    NuisanceFacilityEnumeration,
)
from siri.models.number_of_axles_characteristic import (
    NumberOfAxlesCharacteristic,
)
from siri.models.obstruction import Obstruction
from siri.models.obstruction_type_enum import ObstructionTypeEnum
from siri.models.occupancy import Occupancy
from siri.models.occupancy_enumeration import OccupancyEnumeration
from siri.models.offset_distance import OffsetDistance
from siri.models.offset_structure import OffsetStructure
from siri.models.onward_call_structure import OnwardCallStructure
from siri.models.onward_calls_structure import OnwardCallsStructure
from siri.models.operating_mode_enum import OperatingModeEnum
from siri.models.operational_unit_ref_structure import (
    OperationalUnitRefStructure,
)
from siri.models.operator_action import OperatorAction
from siri.models.operator_action_origin_enum import OperatorActionOriginEnum
from siri.models.operator_action_status_enum import OperatorActionStatusEnum
from siri.models.operator_permission_structure import (
    OperatorPermissionStructure,
)
from siri.models.operator_permissions import OperatorPermissions
from siri.models.operator_ref_structure import OperatorRefStructure
from siri.models.optional_traffic_element_structure import (
    OptionalTrafficElementStructure,
)
from siri.models.order import Order
from siri.models.organisation_ref_structure import OrganisationRefStructure
from siri.models.origin_name import OriginName
from siri.models.origin_ref import OriginRef
from siri.models.other_error import OtherError
from siri.models.other_error_structure import OtherErrorStructure
from siri.models.other_place_equipment import OtherPlaceEquipment
from siri.models.overall_period import OverallPeriod
from siri.models.overall_severity_enum import OverallSeverityEnum
from siri.models.parameterised_action_structure import (
    ParameterisedActionStructure,
)
from siri.models.parameters_ignored_error import ParametersIgnoredError
from siri.models.parameters_ignored_error_structure import (
    ParametersIgnoredErrorStructure,
)
from siri.models.parking_facility import ParkingFacility
from siri.models.parking_facility_enumeration import ParkingFacilityEnumeration
from siri.models.part_of_journey_pattern_scope_calls_between_points import (
    PartOfJourneyPatternScopeCallsBetweenPoints,
)
from siri.models.part_of_journey_pattern_scope_selected_calls import (
    PartOfJourneyPatternScopeSelectedCalls,
)
from siri.models.participant_ref_structure import ParticipantRefStructure
from siri.models.passage_between_trains_structure import (
    PassageBetweenTrainsStructure,
)
from siri.models.passenger_accessibility_needs_structure import (
    PassengerAccessibilityNeedsStructure,
)
from siri.models.passenger_capacity_structure import PassengerCapacityStructure
from siri.models.passenger_comms_facility import PassengerCommsFacility
from siri.models.passenger_comms_facility_enumeration import (
    PassengerCommsFacilityEnumeration,
)
from siri.models.passenger_information_action import PassengerInformationAction
from siri.models.passenger_information_action_structure import (
    PassengerInformationActionStructure,
)
from siri.models.passenger_information_facility import (
    PassengerInformationFacility,
)
from siri.models.passenger_information_facility_enumeration import (
    PassengerInformationFacilityEnumeration,
)
from siri.models.path_junction_ref import PathJunctionRef
from siri.models.path_junction_ref_structure import PathJunctionRefStructure
from siri.models.payload_publication import PayloadPublication
from siri.models.period import Period
from siri.models.permissions_structure import PermissionsStructure
from siri.models.person_category_enum import PersonCategoryEnum
from siri.models.personnel_reason import PersonnelReason
from siri.models.personnel_sub_reason import PersonnelSubReason
from siri.models.perspective_enumeration import PerspectiveEnumeration
from siri.models.place_equipment_structure import PlaceEquipmentStructure
from siri.models.place_name_structure import PlaceNameStructure
from siri.models.places_enum import PlacesEnum
from siri.models.planned_stop_assignment_structure import (
    PlannedStopAssignmentStructure,
)
from siri.models.point import Point
from siri.models.point_1 import Point1
from siri.models.point_array_property_type import PointArrayPropertyType
from siri.models.point_by_coordinates import PointByCoordinates
from siri.models.point_coordinates import PointCoordinates
from siri.models.point_destination import PointDestination
from siri.models.point_in_journey_pattern_ref import PointInJourneyPatternRef
from siri.models.point_projection import PointProjection
from siri.models.point_projection_structure import PointProjectionStructure
from siri.models.point_property import PointProperty
from siri.models.point_property_type import PointPropertyType
from siri.models.point_type import PointType
from siri.models.pollutant_type_enum import PollutantTypeEnum
from siri.models.pollution_information import PollutionInformation
from siri.models.pollution_measurement import PollutionMeasurement
from siri.models.polygon import Polygon
from siri.models.polygon_type import PolygonType
from siri.models.poor_environment_conditions import PoorEnvironmentConditions
from siri.models.poor_environment_type_enum import PoorEnvironmentTypeEnum
from siri.models.pos import Pos
from siri.models.pos_list import PosList
from siri.models.precipitation_detail import PrecipitationDetail
from siri.models.precipitation_information import PrecipitationInformation
from siri.models.precipitation_type_enum import PrecipitationTypeEnum
from siri.models.predefined_location import PredefinedLocation
from siri.models.predefined_location_set import PredefinedLocationSet
from siri.models.predefined_locations_publication import (
    PredefinedLocationsPublication,
)
from siri.models.predictability import Predictability
from siri.models.predictability_enumeration import PredictabilityEnumeration
from siri.models.prediction_inaccurate import PredictionInaccurate
from siri.models.prediction_inaccurate_reason import PredictionInaccurateReason
from siri.models.prediction_inaccurate_reason_enumeration import (
    PredictionInaccurateReasonEnumeration,
)
from siri.models.prediction_quality_structure import PredictionQualityStructure
from siri.models.predictors_enumeration import PredictorsEnumeration
from siri.models.previous_call_structure import PreviousCallStructure
from siri.models.previous_calls_structure import PreviousCallsStructure
from siri.models.probability_of_occurrence_enum import (
    ProbabilityOfOccurrenceEnum,
)
from siri.models.producer_request import ProducerRequest
from siri.models.producer_request_endpoint_structure import (
    ProducerRequestEndpointStructure,
)
from siri.models.producer_response_endpoint_structure import (
    ProducerResponseEndpointStructure,
)
from siri.models.producer_response_structure import ProducerResponseStructure
from siri.models.product_categories_delivery import ProductCategoriesDelivery
from siri.models.product_categories_delivery_structure import (
    ProductCategoriesDeliveryStructure,
)
from siri.models.product_categories_discovery_request_structure import (
    ProductCategoriesDiscoveryRequestStructure,
)
from siri.models.product_categories_request import ProductCategoriesRequest
from siri.models.product_category import ProductCategory
from siri.models.product_category_ref_structure import (
    ProductCategoryRefStructure,
)
from siri.models.product_category_structure import ProductCategoryStructure
from siri.models.production_timetable_answer import ProductionTimetableAnswer
from siri.models.production_timetable_capabilities_request import (
    ProductionTimetableCapabilitiesRequest,
)
from siri.models.production_timetable_capabilities_response import (
    ProductionTimetableCapabilitiesResponse,
)
from siri.models.production_timetable_capabilities_response_structure import (
    ProductionTimetableCapabilitiesResponseStructure,
)
from siri.models.production_timetable_capability_request_policy_structure import (
    ProductionTimetableCapabilityRequestPolicyStructure,
)
from siri.models.production_timetable_deliveries_structure import (
    ProductionTimetableDeliveriesStructure,
)
from siri.models.production_timetable_delivery import (
    ProductionTimetableDelivery,
)
from siri.models.production_timetable_delivery_structure import (
    ProductionTimetableDeliveryStructure,
)
from siri.models.production_timetable_permission import (
    ProductionTimetablePermission,
)
from siri.models.production_timetable_permissions import (
    ProductionTimetablePermissions,
)
from siri.models.production_timetable_request_1 import (
    ProductionTimetableRequest1,
)
from siri.models.production_timetable_request_2 import (
    ProductionTimetableRequest2,
)
from siri.models.production_timetable_request_structure import (
    ProductionTimetableRequestStructure,
)
from siri.models.production_timetable_service_capabilities import (
    ProductionTimetableServiceCapabilities,
)
from siri.models.production_timetable_service_capabilities_structure import (
    ProductionTimetableServiceCapabilitiesStructure,
)
from siri.models.production_timetable_subscription_request import (
    ProductionTimetableSubscriptionRequest,
)
from siri.models.production_timetable_subscription_structure import (
    ProductionTimetableSubscriptionStructure,
)
from siri.models.production_timetable_topic_group_lines import (
    ProductionTimetableTopicGroupLines,
)
from siri.models.progress_between_stops_structure import (
    ProgressBetweenStopsStructure,
)
from siri.models.progress_rate_enumeration import ProgressRateEnumeration
from siri.models.prompt_type import PromptType
from siri.models.pt_advice_structure import PtAdviceStructure
from siri.models.pt_consequence_structure import PtConsequenceStructure
from siri.models.pt_consequences_structure import PtConsequencesStructure
from siri.models.pt_situation_element import PtSituationElement
from siri.models.pt_situation_element_structure import (
    PtSituationElementStructure,
)
from siri.models.public_event import PublicEvent
from siri.models.public_event_type_enum import PublicEventTypeEnum
from siri.models.publish_to_alerts_action import PublishToAlertsAction
from siri.models.publish_to_alerts_action_structure import (
    PublishToAlertsActionStructure,
)
from siri.models.publish_to_display_action import PublishToDisplayAction
from siri.models.publish_to_display_action_structure import (
    PublishToDisplayActionStructure,
)
from siri.models.publish_to_mobile_action import PublishToMobileAction
from siri.models.publish_to_mobile_action_structure import (
    PublishToMobileActionStructure,
)
from siri.models.publish_to_tv_action import PublishToTvAction
from siri.models.publish_to_tv_action_structure import (
    PublishToTvActionStructure,
)
from siri.models.publish_to_web_action import PublishToWebAction
from siri.models.publish_to_web_action_structure import (
    PublishToWebActionStructure,
)
from siri.models.published_line_name import PublishedLineName
from siri.models.publishing_action_structure import PublishingActionStructure
from siri.models.pushed_action_structure import PushedActionStructure
from siri.models.pyschosensory_need_enumeration import (
    PyschosensoryNeedEnumeration,
)
from siri.models.quality_index_enumeration import QualityIndexEnumeration
from siri.models.quay_ref_structure_1 import QuayRefStructure1
from siri.models.quay_ref_structure_2 import QuayRefStructure2
from siri.models.quay_type import QuayType
from siri.models.rail_submode import RailSubmode
from siri.models.rail_submodes_of_transport_enumeration import (
    RailSubmodesOfTransportEnumeration,
)
from siri.models.reason_content_structure import ReasonContentStructure
from siri.models.reason_for_removal import ReasonForRemoval
from siri.models.recommendation_content_structure import (
    RecommendationContentStructure,
)
from siri.models.recommended_action_structure import RecommendedActionStructure
from siri.models.recorded_call import RecordedCall
from siri.models.recorded_call_structure import RecordedCallStructure
from siri.models.recorded_departure_capacities import (
    RecordedDepartureCapacities,
)
from siri.models.recorded_departure_occupancy import RecordedDepartureOccupancy
from siri.models.reference_point_direction_enum import (
    ReferencePointDirectionEnum,
)
from siri.models.reference_settings import ReferenceSettings
from siri.models.reference_type import ReferenceType
from siri.models.references_structure import ReferencesStructure
from siri.models.refreshment_facility import RefreshmentFacility
from siri.models.refreshment_facility_enumeration import (
    RefreshmentFacilityEnumeration,
)
from siri.models.region_ref_structure import RegionRefStructure
from siri.models.related_call_structure import RelatedCallStructure
from siri.models.related_journey import RelatedJourney
from siri.models.related_journey_part_structure import (
    RelatedJourneyPartStructure,
)
from siri.models.related_journey_structure import RelatedJourneyStructure
from siri.models.related_situation_structure import RelatedSituationStructure
from siri.models.related_to_enumeration import RelatedToEnumeration
from siri.models.relative_time import RelativeTime
from siri.models.relative_traffic_flow_enum import RelativeTrafficFlowEnum
from siri.models.remark_content_structure import RemarkContentStructure
from siri.models.remedy_structure import RemedyStructure
from siri.models.remedy_type_enumeration import RemedyTypeEnumeration
from siri.models.removed_dated_vehicle_journey_structure import (
    RemovedDatedVehicleJourneyStructure,
)
from siri.models.removed_service_journey_interchange_structure import (
    RemovedServiceJourneyInterchangeStructure,
)
from siri.models.report_type import ReportType
from siri.models.report_type_enumeration import ReportTypeEnumeration
from siri.models.request_structure import RequestStructure
from siri.models.request_timestamp import RequestTimestamp
from siri.models.request_type_enum import RequestTypeEnum
from siri.models.requestor_ref import RequestorRef
from siri.models.rerouting_management import ReroutingManagement
from siri.models.rerouting_management_type_enum import (
    ReroutingManagementTypeEnum,
)
from siri.models.reserved_space_facility import ReservedSpaceFacility
from siri.models.reserved_space_facility_enumeration import (
    ReservedSpaceFacilityEnumeration,
)
from siri.models.response_endpoint_structure import ResponseEndpointStructure
from siri.models.response_enum import ResponseEnum
from siri.models.response_status import ResponseStatus
from siri.models.response_structure import ResponseStructure
from siri.models.response_timestamp import ResponseTimestamp
from siri.models.retail_facility import RetailFacility
from siri.models.retail_facility_enumeration import RetailFacilityEnumeration
from siri.models.reverse_property_name import ReversePropertyName
from siri.models.road_conditions import RoadConditions
from siri.models.road_filter_structure import RoadFilterStructure
from siri.models.road_maintenance_type_enum import RoadMaintenanceTypeEnum
from siri.models.road_operator_service_disruption import (
    RoadOperatorServiceDisruption,
)
from siri.models.road_operator_service_disruption_type_enum import (
    RoadOperatorServiceDisruptionTypeEnum,
)
from siri.models.road_or_carriageway_or_lane_management import (
    RoadOrCarriagewayOrLaneManagement,
)
from siri.models.road_or_carriageway_or_lane_management_type_enum import (
    RoadOrCarriagewayOrLaneManagementTypeEnum,
)
from siri.models.road_situation_element import RoadSituationElement
from siri.models.road_situation_element_structure import (
    RoadSituationElementStructure,
)
from siri.models.road_surface_condition_information import (
    RoadSurfaceConditionInformation,
)
from siri.models.road_surface_condition_measurements import (
    RoadSurfaceConditionMeasurements,
)
from siri.models.roadside_assistance import RoadsideAssistance
from siri.models.roadside_assistance_type_enum import (
    RoadsideAssistanceTypeEnum,
)
from siri.models.roadside_reference_point import RoadsideReferencePoint
from siri.models.roadside_reference_point_linear import (
    RoadsideReferencePointLinear,
)
from siri.models.roadside_reference_point_primary_location import (
    RoadsideReferencePointPrimaryLocation,
)
from siri.models.roadside_reference_point_secondary_location import (
    RoadsideReferencePointSecondaryLocation,
)
from siri.models.roadside_service_disruption import RoadsideServiceDisruption
from siri.models.roadside_service_disruption_type_enum import (
    RoadsideServiceDisruptionTypeEnum,
)
from siri.models.roadworks import Roadworks
from siri.models.roadworks_duration_enum import RoadworksDurationEnum
from siri.models.roadworks_scale_enum import RoadworksScaleEnum
from siri.models.route_direction_structure import RouteDirectionStructure
from siri.models.route_link_ref_structure import RouteLinkRefStructure
from siri.models.route_name import RouteName
from siri.models.route_point_type import RoutePointType
from siri.models.route_point_type_enumeration import RoutePointTypeEnumeration
from siri.models.route_ref_structure import RouteRefStructure
from siri.models.sanitary_facility import SanitaryFacility
from siri.models.sanitary_facility_enumeration import (
    SanitaryFacilityEnumeration,
)
from siri.models.scope_type_enumeration import ScopeTypeEnumeration
from siri.models.section_ref_structure import SectionRefStructure
from siri.models.self_drive_submode import SelfDriveSubmode
from siri.models.self_drive_submodes_of_transport_enumeration import (
    SelfDriveSubmodesOfTransportEnumeration,
)
from siri.models.sensitivity_enumeration import SensitivityEnumeration
from siri.models.service_capabilities_request_structure import (
    ServiceCapabilitiesRequestStructure,
)
from siri.models.service_condition_enumeration import (
    ServiceConditionEnumeration,
)
from siri.models.service_delivery import ServiceDelivery
from siri.models.service_delivery_body_structure import (
    ServiceDeliveryBodyStructure,
)
from siri.models.service_delivery_error_condition_element import (
    ServiceDeliveryErrorConditionElement,
)
from siri.models.service_delivery_error_condition_structure import (
    ServiceDeliveryErrorConditionStructure,
)
from siri.models.service_delivery_request_status_group_error_condition import (
    ServiceDeliveryRequestStatusGroupErrorCondition,
)
from siri.models.service_delivery_structure import ServiceDeliveryStructure
from siri.models.service_exception import ServiceException
from siri.models.service_exception_enumeration import (
    ServiceExceptionEnumeration,
)
from siri.models.service_exception_structure import ServiceExceptionStructure
from siri.models.service_feature import ServiceFeature
from siri.models.service_feature_ref import ServiceFeatureRef
from siri.models.service_feature_ref_structure import (
    ServiceFeatureRefStructure,
)
from siri.models.service_feature_structure import ServiceFeatureStructure
from siri.models.service_features_delivery import ServiceFeaturesDelivery
from siri.models.service_features_delivery_structure import (
    ServiceFeaturesDeliveryStructure,
)
from siri.models.service_features_discovery_request_structure import (
    ServiceFeaturesDiscoveryRequestStructure,
)
from siri.models.service_features_request import ServiceFeaturesRequest
from siri.models.service_journey_interchange_structure import (
    ServiceJourneyInterchangeStructure,
)
from siri.models.service_link_view_structure import ServiceLinkViewStructure
from siri.models.service_link_views_structure import ServiceLinkViewsStructure
from siri.models.service_not_available_error import ServiceNotAvailableError
from siri.models.service_not_available_error_structure import (
    ServiceNotAvailableErrorStructure,
)
from siri.models.service_request import ServiceRequest
from siri.models.service_request_context_structure import (
    ServiceRequestContextStructure,
)
from siri.models.service_request_structure import ServiceRequestStructure
from siri.models.severity import Severity
from siri.models.severity_enumeration import SeverityEnumeration
from siri.models.sign_setting import SignSetting
from siri.models.simple_action_structure import SimpleActionStructure
from siri.models.simple_contact_structure import SimpleContactStructure
from siri.models.siri import Siri
from siri.models.siri_producer_rpc_port_check_status import (
    SiriProducerRpcPortCheckStatus,
)
from siri.models.siri_producer_rpc_port_check_status_input import (
    SiriProducerRpcPortCheckStatusInput,
)
from siri.models.siri_producer_rpc_port_check_status_output import (
    SiriProducerRpcPortCheckStatusOutput,
)
from siri.models.siri_producer_rpc_port_connection_links_discovery import (
    SiriProducerRpcPortConnectionLinksDiscovery,
)
from siri.models.siri_producer_rpc_port_connection_links_discovery_input import (
    SiriProducerRpcPortConnectionLinksDiscoveryInput,
)
from siri.models.siri_producer_rpc_port_connection_links_discovery_output import (
    SiriProducerRpcPortConnectionLinksDiscoveryOutput,
)
from siri.models.siri_producer_rpc_port_data_supply import (
    SiriProducerRpcPortDataSupply,
)
from siri.models.siri_producer_rpc_port_data_supply_input import (
    SiriProducerRpcPortDataSupplyInput,
)
from siri.models.siri_producer_rpc_port_data_supply_output import (
    SiriProducerRpcPortDataSupplyOutput,
)
from siri.models.siri_producer_rpc_port_delete_subscription import (
    SiriProducerRpcPortDeleteSubscription,
)
from siri.models.siri_producer_rpc_port_delete_subscription_input import (
    SiriProducerRpcPortDeleteSubscriptionInput,
)
from siri.models.siri_producer_rpc_port_delete_subscription_output import (
    SiriProducerRpcPortDeleteSubscriptionOutput,
)
from siri.models.siri_producer_rpc_port_get_capabilities import (
    SiriProducerRpcPortGetCapabilities,
)
from siri.models.siri_producer_rpc_port_get_capabilities_input import (
    SiriProducerRpcPortGetCapabilitiesInput,
)
from siri.models.siri_producer_rpc_port_get_capabilities_output import (
    SiriProducerRpcPortGetCapabilitiesOutput,
)
from siri.models.siri_producer_rpc_port_get_connection_monitoring import (
    SiriProducerRpcPortGetConnectionMonitoring,
)
from siri.models.siri_producer_rpc_port_get_connection_monitoring_input import (
    SiriProducerRpcPortGetConnectionMonitoringInput,
)
from siri.models.siri_producer_rpc_port_get_connection_monitoring_output import (
    SiriProducerRpcPortGetConnectionMonitoringOutput,
)
from siri.models.siri_producer_rpc_port_get_connection_timetable import (
    SiriProducerRpcPortGetConnectionTimetable,
)
from siri.models.siri_producer_rpc_port_get_connection_timetable_input import (
    SiriProducerRpcPortGetConnectionTimetableInput,
)
from siri.models.siri_producer_rpc_port_get_connection_timetable_output import (
    SiriProducerRpcPortGetConnectionTimetableOutput,
)
from siri.models.siri_producer_rpc_port_get_control_action import (
    SiriProducerRpcPortGetControlAction,
)
from siri.models.siri_producer_rpc_port_get_control_action_input import (
    SiriProducerRpcPortGetControlActionInput,
)
from siri.models.siri_producer_rpc_port_get_control_action_output import (
    SiriProducerRpcPortGetControlActionOutput,
)
from siri.models.siri_producer_rpc_port_get_estimated_timetable import (
    SiriProducerRpcPortGetEstimatedTimetable,
)
from siri.models.siri_producer_rpc_port_get_estimated_timetable_input import (
    SiriProducerRpcPortGetEstimatedTimetableInput,
)
from siri.models.siri_producer_rpc_port_get_estimated_timetable_output import (
    SiriProducerRpcPortGetEstimatedTimetableOutput,
)
from siri.models.siri_producer_rpc_port_get_facility_monitoring import (
    SiriProducerRpcPortGetFacilityMonitoring,
)
from siri.models.siri_producer_rpc_port_get_facility_monitoring_input import (
    SiriProducerRpcPortGetFacilityMonitoringInput,
)
from siri.models.siri_producer_rpc_port_get_facility_monitoring_output import (
    SiriProducerRpcPortGetFacilityMonitoringOutput,
)
from siri.models.siri_producer_rpc_port_get_general_message import (
    SiriProducerRpcPortGetGeneralMessage,
)
from siri.models.siri_producer_rpc_port_get_general_message_input import (
    SiriProducerRpcPortGetGeneralMessageInput,
)
from siri.models.siri_producer_rpc_port_get_general_message_output import (
    SiriProducerRpcPortGetGeneralMessageOutput,
)
from siri.models.siri_producer_rpc_port_get_multiple_stop_monitoring import (
    SiriProducerRpcPortGetMultipleStopMonitoring,
)
from siri.models.siri_producer_rpc_port_get_multiple_stop_monitoring_input import (
    SiriProducerRpcPortGetMultipleStopMonitoringInput,
)
from siri.models.siri_producer_rpc_port_get_multiple_stop_monitoring_output import (
    SiriProducerRpcPortGetMultipleStopMonitoringOutput,
)
from siri.models.siri_producer_rpc_port_get_production_timetable import (
    SiriProducerRpcPortGetProductionTimetable,
)
from siri.models.siri_producer_rpc_port_get_production_timetable_input import (
    SiriProducerRpcPortGetProductionTimetableInput,
)
from siri.models.siri_producer_rpc_port_get_production_timetable_output import (
    SiriProducerRpcPortGetProductionTimetableOutput,
)
from siri.models.siri_producer_rpc_port_get_siri_service import (
    SiriProducerRpcPortGetSiriService,
)
from siri.models.siri_producer_rpc_port_get_siri_service_input import (
    SiriProducerRpcPortGetSiriServiceInput,
)
from siri.models.siri_producer_rpc_port_get_siri_service_output import (
    SiriProducerRpcPortGetSiriServiceOutput,
)
from siri.models.siri_producer_rpc_port_get_situation_exchange import (
    SiriProducerRpcPortGetSituationExchange,
)
from siri.models.siri_producer_rpc_port_get_situation_exchange_input import (
    SiriProducerRpcPortGetSituationExchangeInput,
)
from siri.models.siri_producer_rpc_port_get_situation_exchange_output import (
    SiriProducerRpcPortGetSituationExchangeOutput,
)
from siri.models.siri_producer_rpc_port_get_stop_monitoring import (
    SiriProducerRpcPortGetStopMonitoring,
)
from siri.models.siri_producer_rpc_port_get_stop_monitoring_input import (
    SiriProducerRpcPortGetStopMonitoringInput,
)
from siri.models.siri_producer_rpc_port_get_stop_monitoring_output import (
    SiriProducerRpcPortGetStopMonitoringOutput,
)
from siri.models.siri_producer_rpc_port_get_stop_timetable import (
    SiriProducerRpcPortGetStopTimetable,
)
from siri.models.siri_producer_rpc_port_get_stop_timetable_input import (
    SiriProducerRpcPortGetStopTimetableInput,
)
from siri.models.siri_producer_rpc_port_get_stop_timetable_output import (
    SiriProducerRpcPortGetStopTimetableOutput,
)
from siri.models.siri_producer_rpc_port_get_vehicle_monitoring import (
    SiriProducerRpcPortGetVehicleMonitoring,
)
from siri.models.siri_producer_rpc_port_get_vehicle_monitoring_input import (
    SiriProducerRpcPortGetVehicleMonitoringInput,
)
from siri.models.siri_producer_rpc_port_get_vehicle_monitoring_output import (
    SiriProducerRpcPortGetVehicleMonitoringOutput,
)
from siri.models.siri_producer_rpc_port_lines_discovery import (
    SiriProducerRpcPortLinesDiscovery,
)
from siri.models.siri_producer_rpc_port_lines_discovery_input import (
    SiriProducerRpcPortLinesDiscoveryInput,
)
from siri.models.siri_producer_rpc_port_lines_discovery_output import (
    SiriProducerRpcPortLinesDiscoveryOutput,
)
from siri.models.siri_producer_rpc_port_stop_points_discovery import (
    SiriProducerRpcPortStopPointsDiscovery,
)
from siri.models.siri_producer_rpc_port_stop_points_discovery_input import (
    SiriProducerRpcPortStopPointsDiscoveryInput,
)
from siri.models.siri_producer_rpc_port_stop_points_discovery_output import (
    SiriProducerRpcPortStopPointsDiscoveryOutput,
)
from siri.models.siri_producer_rpc_port_subscribe import (
    SiriProducerRpcPortSubscribe,
)
from siri.models.siri_producer_rpc_port_subscribe_input import (
    SiriProducerRpcPortSubscribeInput,
)
from siri.models.siri_producer_rpc_port_subscribe_output import (
    SiriProducerRpcPortSubscribeOutput,
)
from siri.models.siri_service_answer import SiriServiceAnswer
from siri.models.siri_service_delivery_structure import (
    SiriServiceDeliveryStructure,
)
from siri.models.siri_service_request import SiriServiceRequest
from siri.models.siri_subscription_request_structure import (
    SiriSubscriptionRequestStructure,
)
from siri.models.site_measurements import SiteMeasurements
from siri.models.site_ref import SiteRef
from siri.models.site_ref_structure import SiteRefStructure
from siri.models.situation import Situation
from siri.models.situation_element_structure import SituationElementStructure
from siri.models.situation_exchange_answer import SituationExchangeAnswer
from siri.models.situation_exchange_capabilities_request import (
    SituationExchangeCapabilitiesRequest,
)
from siri.models.situation_exchange_capabilities_response import (
    SituationExchangeCapabilitiesResponse,
)
from siri.models.situation_exchange_capabilities_response_structure import (
    SituationExchangeCapabilitiesResponseStructure,
)
from siri.models.situation_exchange_deliveries_structure import (
    SituationExchangeDeliveriesStructure,
)
from siri.models.situation_exchange_delivery import SituationExchangeDelivery
from siri.models.situation_exchange_delivery_structure import (
    SituationExchangeDeliveryStructure,
)
from siri.models.situation_exchange_payload_group_situations import (
    SituationExchangePayloadGroupSituations,
)
from siri.models.situation_exchange_permissions import (
    SituationExchangePermissions,
)
from siri.models.situation_exchange_request_1 import SituationExchangeRequest1
from siri.models.situation_exchange_request_2 import SituationExchangeRequest2
from siri.models.situation_exchange_request_structure import (
    SituationExchangeRequestStructure,
)
from siri.models.situation_exchange_service_capabilities import (
    SituationExchangeServiceCapabilities,
)
from siri.models.situation_exchange_service_capabilities_structure import (
    SituationExchangeServiceCapabilitiesStructure,
)
from siri.models.situation_exchange_service_permission_structure import (
    SituationExchangeServicePermissionStructure,
)
from siri.models.situation_exchange_subscription_request import (
    SituationExchangeSubscriptionRequest,
)
from siri.models.situation_exchange_subscription_structure import (
    SituationExchangeSubscriptionStructure,
)
from siri.models.situation_exchange_topic_group_situation_road_filter import (
    SituationExchangeTopicGroupSituationRoadFilter,
)
from siri.models.situation_full_ref import SituationFullRef
from siri.models.situation_full_ref_structure import SituationFullRefStructure
from siri.models.situation_network_filter_group_lines import (
    SituationNetworkFilterGroupLines,
)
from siri.models.situation_number import SituationNumber
from siri.models.situation_publication import SituationPublication
from siri.models.situation_record import SituationRecord
from siri.models.situation_ref import SituationRef
from siri.models.situation_ref_structure import SituationRefStructure
from siri.models.situation_shared_ref_structure import (
    SituationSharedRefStructure,
)
from siri.models.situation_simple_ref import SituationSimpleRef
from siri.models.situation_simple_ref_structure import (
    SituationSimpleRefStructure,
)
from siri.models.situation_source_structure import SituationSourceStructure
from siri.models.situation_source_type_enumeration import (
    SituationSourceTypeEnumeration,
)
from siri.models.situation_version import SituationVersion
from siri.models.source import Source
from siri.models.source_type_enum import SourceTypeEnum
from siri.models.speed_management import SpeedManagement
from siri.models.speed_management_type_enum import SpeedManagementTypeEnum
from siri.models.speed_percentile import SpeedPercentile
from siri.models.srs_name import SrsName
from siri.models.status import Status
from siri.models.status_enumeration import StatusEnumeration
from siri.models.status_response_structure import StatusResponseStructure
from siri.models.step_free_access import StepFreeAccess
from siri.models.stop_area_ref_structure import StopAreaRefStructure
from siri.models.stop_assignment_structure import StopAssignmentStructure
from siri.models.stop_line_notice import StopLineNotice
from siri.models.stop_line_notice_cancellation import (
    StopLineNoticeCancellation,
)
from siri.models.stop_line_notice_cancellation_structure import (
    StopLineNoticeCancellationStructure,
)
from siri.models.stop_line_notice_structure import StopLineNoticeStructure
from siri.models.stop_monitor_permission_structure import (
    StopMonitorPermissionStructure,
)
from siri.models.stop_monitoring_answer import StopMonitoringAnswer
from siri.models.stop_monitoring_capabilities_request import (
    StopMonitoringCapabilitiesRequest,
)
from siri.models.stop_monitoring_capabilities_response import (
    StopMonitoringCapabilitiesResponse,
)
from siri.models.stop_monitoring_capabilities_response_structure import (
    StopMonitoringCapabilitiesResponseStructure,
)
from siri.models.stop_monitoring_capability_request_policy_structure import (
    StopMonitoringCapabilityRequestPolicyStructure,
)
from siri.models.stop_monitoring_deliveries_structure import (
    StopMonitoringDeliveriesStructure,
)
from siri.models.stop_monitoring_delivery import StopMonitoringDelivery
from siri.models.stop_monitoring_delivery_structure import (
    StopMonitoringDeliveryStructure,
)
from siri.models.stop_monitoring_detail_enumeration import (
    StopMonitoringDetailEnumeration,
)
from siri.models.stop_monitoring_filter_structure import (
    StopMonitoringFilterStructure,
)
from siri.models.stop_monitoring_multiple_request_1 import (
    StopMonitoringMultipleRequest1,
)
from siri.models.stop_monitoring_multiple_request_2 import (
    StopMonitoringMultipleRequest2,
)
from siri.models.stop_monitoring_multiple_request_structure import (
    StopMonitoringMultipleRequestStructure,
)
from siri.models.stop_monitoring_permissions import StopMonitoringPermissions
from siri.models.stop_monitoring_request_1 import StopMonitoringRequest1
from siri.models.stop_monitoring_request_2 import StopMonitoringRequest2
from siri.models.stop_monitoring_request_policy_group_maximum_number_of_calls import (
    StopMonitoringRequestPolicyGroupMaximumNumberOfCalls,
)
from siri.models.stop_monitoring_request_structure import (
    StopMonitoringRequestStructure,
)
from siri.models.stop_monitoring_service_capabilities import (
    StopMonitoringServiceCapabilities,
)
from siri.models.stop_monitoring_service_capabilities_structure import (
    StopMonitoringServiceCapabilitiesStructure,
)
from siri.models.stop_monitoring_service_permission_structure import (
    StopMonitoringServicePermissionStructure,
)
from siri.models.stop_monitoring_subscription_request import (
    StopMonitoringSubscriptionRequest,
)
from siri.models.stop_monitoring_subscription_structure import (
    StopMonitoringSubscriptionStructure,
)
from siri.models.stop_notice import StopNotice
from siri.models.stop_notice_cancellation import StopNoticeCancellation
from siri.models.stop_notice_cancellation_structure import (
    StopNoticeCancellationStructure,
)
from siri.models.stop_notice_structure import StopNoticeStructure
from siri.models.stop_path_link_ref_structure import StopPathLinkRefStructure
from siri.models.stop_place_component_ref_structure import (
    StopPlaceComponentRefStructure,
)
from siri.models.stop_place_component_type_enumeration import (
    StopPlaceComponentTypeEnumeration,
)
from siri.models.stop_place_entrance_ref_structure import (
    StopPlaceEntranceRefStructure,
)
from siri.models.stop_place_ref import StopPlaceRef
from siri.models.stop_place_ref_structure import StopPlaceRefStructure
from siri.models.stop_place_refs_structure import StopPlaceRefsStructure
from siri.models.stop_place_space_ref_structure import (
    StopPlaceSpaceRefStructure,
)
from siri.models.stop_place_status_enumeration import (
    StopPlaceStatusEnumeration,
)
from siri.models.stop_place_type_enumeration import StopPlaceTypeEnumeration
from siri.models.stop_point_allocation import StopPointAllocation
from siri.models.stop_point_in_pattern_structure import (
    StopPointInPatternStructure,
)
from siri.models.stop_point_name import StopPointName
from siri.models.stop_point_ref import StopPointRef
from siri.models.stop_point_ref_structure import StopPointRefStructure
from siri.models.stop_point_status_time_scope import StopPointStatusTimeScope
from siri.models.stop_point_type import StopPointType
from siri.models.stop_point_type_enumeration import StopPointTypeEnumeration
from siri.models.stop_points_delivery import StopPointsDelivery
from siri.models.stop_points_delivery_structure import (
    StopPointsDeliveryStructure,
)
from siri.models.stop_points_detail_enumeration import (
    StopPointsDetailEnumeration,
)
from siri.models.stop_points_discovery_answer import StopPointsDiscoveryAnswer
from siri.models.stop_points_discovery_request import (
    StopPointsDiscoveryRequest,
)
from siri.models.stop_points_discovery_request_structure import (
    StopPointsDiscoveryRequestStructure,
)
from siri.models.stop_points_request import StopPointsRequest
from siri.models.stop_refs import StopRefs
from siri.models.stop_timetable_answer import StopTimetableAnswer
from siri.models.stop_timetable_capabilities_request import (
    StopTimetableCapabilitiesRequest,
)
from siri.models.stop_timetable_capabilities_response import (
    StopTimetableCapabilitiesResponse,
)
from siri.models.stop_timetable_capabilities_response_structure import (
    StopTimetableCapabilitiesResponseStructure,
)
from siri.models.stop_timetable_capability_request_policy_structure import (
    StopTimetableCapabilityRequestPolicyStructure,
)
from siri.models.stop_timetable_deliveries_structure import (
    StopTimetableDeliveriesStructure,
)
from siri.models.stop_timetable_delivery import StopTimetableDelivery
from siri.models.stop_timetable_delivery_structure import (
    StopTimetableDeliveryStructure,
)
from siri.models.stop_timetable_permissions import StopTimetablePermissions
from siri.models.stop_timetable_request_1 import StopTimetableRequest1
from siri.models.stop_timetable_request_2 import StopTimetableRequest2
from siri.models.stop_timetable_request_structure import (
    StopTimetableRequestStructure,
)
from siri.models.stop_timetable_service_capabilities import (
    StopTimetableServiceCapabilities,
)
from siri.models.stop_timetable_service_capabilities_structure import (
    StopTimetableServiceCapabilitiesStructure,
)
from siri.models.stop_timetable_service_permission_structure import (
    StopTimetableServicePermissionStructure,
)
from siri.models.stop_timetable_subscription_request import (
    StopTimetableSubscriptionRequest,
)
from siri.models.stop_timetable_subscription_structure import (
    StopTimetableSubscriptionStructure,
)
from siri.models.stop_visit_type_enumeration import StopVisitTypeEnumeration
from siri.models.stopping_position_changed_departure_structure import (
    StoppingPositionChangedDepartureStructure,
)
from siri.models.subject_type_of_works_enum import SubjectTypeOfWorksEnum
from siri.models.subjects import Subjects
from siri.models.subscription import Subscription
from siri.models.subscription_answer import SubscriptionAnswer
from siri.models.subscription_context_structure import (
    SubscriptionContextStructure,
)
from siri.models.subscription_filter_ref_structure import (
    SubscriptionFilterRefStructure,
)
from siri.models.subscription_filter_structure import (
    SubscriptionFilterStructure,
)
from siri.models.subscription_qualifier_structure import (
    SubscriptionQualifierStructure,
)
from siri.models.subscription_ref_structure import SubscriptionRefStructure
from siri.models.subscription_request_1 import SubscriptionRequest1
from siri.models.subscription_request_2 import SubscriptionRequest2
from siri.models.subscription_request_structure import (
    SubscriptionRequestStructure,
)
from siri.models.subscription_response import SubscriptionResponse
from siri.models.subscription_response_body_structure import (
    SubscriptionResponseBodyStructure,
)
from siri.models.subscription_response_structure import (
    SubscriptionResponseStructure,
)
from siri.models.subscription_state_enum import SubscriptionStateEnum
from siri.models.subscription_terminated_notification import (
    SubscriptionTerminatedNotification,
)
from siri.models.subscription_terminated_notification_structure import (
    SubscriptionTerminatedNotificationStructure,
)
from siri.models.suitability_enumeration import SuitabilityEnumeration
from siri.models.suitability_structure import SuitabilityStructure
from siri.models.summary_content_structure import SummaryContentStructure
from siri.models.supplementary_positional_description import (
    SupplementaryPositionalDescription,
)
from siri.models.surface_array_property_type import SurfaceArrayPropertyType
from siri.models.surface_property import SurfaceProperty
from siri.models.surface_property_type import SurfacePropertyType
from siri.models.target import Target
from siri.models.target_element import TargetElement
from siri.models.target_point import TargetPoint
from siri.models.targeted_call import TargetedCall
from siri.models.targeted_call_structure import TargetedCallStructure
from siri.models.targeted_interchange_structure import (
    TargetedInterchangeStructure,
)
from siri.models.targeted_vehicle_journey import TargetedVehicleJourney
from siri.models.targeted_vehicle_journey_structure import (
    TargetedVehicleJourneyStructure,
)
from siri.models.taxi_submode import TaxiSubmode
from siri.models.taxi_submodes_of_transport_enumeration import (
    TaxiSubmodesOfTransportEnumeration,
)
from siri.models.telecabin_submode import TelecabinSubmode
from siri.models.telecabin_submodes_of_transport_enumeration import (
    TelecabinSubmodesOfTransportEnumeration,
)
from siri.models.temperature import Temperature
from siri.models.temperature_information import TemperatureInformation
from siri.models.temporal_group_repetitions import TemporalGroupRepetitions
from siri.models.terminate_subscription_request import (
    TerminateSubscriptionRequest,
)
from siri.models.terminate_subscription_request_body_structure import (
    TerminateSubscriptionRequestBodyStructure,
)
from siri.models.terminate_subscription_request_structure import (
    TerminateSubscriptionRequestStructure,
)
from siri.models.terminate_subscription_response import (
    TerminateSubscriptionResponse,
)
from siri.models.terminate_subscription_response_structure import (
    TerminateSubscriptionResponseStructure,
)
from siri.models.termination_response_status_structure import (
    TerminationResponseStatusStructure,
)
from siri.models.textual_content_structure import TextualContentStructure
from siri.models.ticket_restriction_enumeration import (
    TicketRestrictionEnumeration,
)
from siri.models.ticket_restriction_type import TicketRestrictionType
from siri.models.ticketing_facility import TicketingFacility
from siri.models.ticketing_facility_enumeration import (
    TicketingFacilityEnumeration,
)
from siri.models.time_period_by_hour import TimePeriodByHour
from siri.models.time_period_of_day import TimePeriodOfDay
from siri.models.timeband_structure import TimebandStructure
from siri.models.timed_calls import TimedCalls
from siri.models.timetable_type import TimetableType
from siri.models.timetable_type_enumeration import TimetableTypeEnumeration
from siri.models.timetable_validity_period import TimetableValidityPeriod
from siri.models.timetabled_feeder_arrival import TimetabledFeederArrival
from siri.models.timetabled_feeder_arrival_cancellation import (
    TimetabledFeederArrivalCancellation,
)
from siri.models.timetabled_feeder_arrival_cancellation_structure import (
    TimetabledFeederArrivalCancellationStructure,
)
from siri.models.timetabled_feeder_arrival_structure import (
    TimetabledFeederArrivalStructure,
)
from siri.models.timetabled_stop_visit_cancellation_structure import (
    TimetabledStopVisitCancellationStructure,
)
from siri.models.timetabled_stop_visit_structure import (
    TimetabledStopVisitStructure,
)
from siri.models.timing_point import TimingPoint
from siri.models.to_service_journey_interchange_structure import (
    ToServiceJourneyInterchangeStructure,
)
from siri.models.tpeg_area_descriptor import TpegAreaDescriptor
from siri.models.tpeg_area_location import TpegAreaLocation
from siri.models.tpeg_descriptor import TpegDescriptor
from siri.models.tpeg_framed_point import TpegFramedPoint
from siri.models.tpeg_geometric_area import TpegGeometricArea
from siri.models.tpeg_height import TpegHeight
from siri.models.tpeg_ilc_point_descriptor import TpegIlcPointDescriptor
from siri.models.tpeg_junction import TpegJunction
from siri.models.tpeg_junction_point_descriptor import (
    TpegJunctionPointDescriptor,
)
from siri.models.tpeg_linear_location import TpegLinearLocation
from siri.models.tpeg_loc01_area_location_subtype_enum import (
    TpegLoc01AreaLocationSubtypeEnum,
)
from siri.models.tpeg_loc01_framed_point_location_subtype_enum import (
    TpegLoc01FramedPointLocationSubtypeEnum,
)
from siri.models.tpeg_loc01_linear_location_subtype_enum import (
    TpegLoc01LinearLocationSubtypeEnum,
)
from siri.models.tpeg_loc01_simple_point_location_subtype_enum import (
    TpegLoc01SimplePointLocationSubtypeEnum,
)
from siri.models.tpeg_loc02_direction_type_enum import (
    TpegLoc02DirectionTypeEnum,
)
from siri.models.tpeg_loc03_area_descriptor_subtype_enum import (
    TpegLoc03AreaDescriptorSubtypeEnum,
)
from siri.models.tpeg_loc03_ilc_point_descriptor_subtype_enum import (
    TpegLoc03IlcPointDescriptorSubtypeEnum,
)
from siri.models.tpeg_loc03_junction_point_descriptor_subtype_enum import (
    TpegLoc03JunctionPointDescriptorSubtypeEnum,
)
from siri.models.tpeg_loc03_other_point_descriptor_subtype_enum import (
    TpegLoc03OtherPointDescriptorSubtypeEnum,
)
from siri.models.tpeg_loc04_height_type_enum import TpegLoc04HeightTypeEnum
from siri.models.tpeg_named_only_area import TpegNamedOnlyArea
from siri.models.tpeg_non_junction_point import TpegNonJunctionPoint
from siri.models.tpeg_other_point_descriptor import TpegOtherPointDescriptor
from siri.models.tpeg_point import TpegPoint
from siri.models.tpeg_point_descriptor import TpegPointDescriptor
from siri.models.tpeg_point_location import TpegPointLocation
from siri.models.tpeg_simple_point import TpegSimplePoint
from siri.models.traffic_concentration import TrafficConcentration
from siri.models.traffic_constriction_type_enum import (
    TrafficConstrictionTypeEnum,
)
from siri.models.traffic_element import TrafficElement
from siri.models.traffic_flow import TrafficFlow
from siri.models.traffic_flow_characteristics_enum import (
    TrafficFlowCharacteristicsEnum,
)
from siri.models.traffic_headway import TrafficHeadway
from siri.models.traffic_speed import TrafficSpeed
from siri.models.traffic_status_enum import TrafficStatusEnum
from siri.models.traffic_status_value import TrafficStatusValue
from siri.models.traffic_trend_type_enum import TrafficTrendTypeEnum
from siri.models.traffic_type_enum import TrafficTypeEnum
from siri.models.traffic_value import TrafficValue
from siri.models.traffic_view import TrafficView
from siri.models.traffic_view_publication import TrafficViewPublication
from siri.models.traffic_view_record import TrafficViewRecord
from siri.models.train import Train
from siri.models.train_block_part_structure import TrainBlockPartStructure
from siri.models.train_component import TrainComponent
from siri.models.train_component_ref import TrainComponentRef
from siri.models.train_component_ref_structure import (
    TrainComponentRefStructure,
)
from siri.models.train_component_structure import TrainComponentStructure
from siri.models.train_element import TrainElement
from siri.models.train_element_ref import TrainElementRef
from siri.models.train_element_ref_structure import TrainElementRefStructure
from siri.models.train_element_structure import TrainElementStructure
from siri.models.train_element_type_enumeration import (
    TrainElementTypeEnumeration,
)
from siri.models.train_group_train_components import TrainGroupTrainComponents
from siri.models.train_in_compound_train import TrainInCompoundTrain
from siri.models.train_in_compound_train_group_passages import (
    TrainInCompoundTrainGroupPassages,
)
from siri.models.train_in_compound_train_ref import TrainInCompoundTrainRef
from siri.models.train_in_compound_train_ref_structure import (
    TrainInCompoundTrainRefStructure,
)
from siri.models.train_in_compound_train_structure import (
    TrainInCompoundTrainStructure,
)
from siri.models.train_number_ref_structure import TrainNumberRefStructure
from siri.models.train_operational_info_group_journey_parts import (
    TrainOperationalInfoGroupJourneyParts,
)
from siri.models.train_operational_info_group_train_numbers import (
    TrainOperationalInfoGroupTrainNumbers,
)
from siri.models.train_part_ref_structure import TrainPartRefStructure
from siri.models.train_ref import TrainRef
from siri.models.train_ref_structure import TrainRefStructure
from siri.models.train_size_enumeration import TrainSizeEnumeration
from siri.models.train_structure import TrainStructure
from siri.models.tram_submode import TramSubmode
from siri.models.tram_submodes_of_transport_enumeration import (
    TramSubmodesOfTransportEnumeration,
)
from siri.models.transit_information import TransitInformation
from siri.models.transit_service_information_enum import (
    TransitServiceInformationEnum,
)
from siri.models.transit_service_type_enum import TransitServiceTypeEnum
from siri.models.transport_description_structure import (
    TransportDescriptionStructure,
)
from siri.models.travel_time_trend_type_enum import TravelTimeTrendTypeEnum
from siri.models.travel_time_type_enum import TravelTimeTypeEnum
from siri.models.travel_time_value import TravelTimeValue
from siri.models.type_of_activated_journey_enumeration import (
    TypeOfActivatedJourneyEnumeration,
)
from siri.models.type_of_fuel_enumeration import TypeOfFuelEnumeration
from siri.models.type_of_nested_quay_enumeration import (
    TypeOfNestedQuayEnumeration,
)
from siri.models.type_of_value import TypeOfValue
from siri.models.type_of_value_ref_structure import TypeOfValueRefStructure
from siri.models.type_of_value_structure import TypeOfValueStructure
from siri.models.type_of_vehicle_fuel_structure import (
    TypeOfVehicleFuelStructure,
)
from siri.models.types_of_value import TypesOfValue
from siri.models.types_of_value_structure import TypesOfValueStructure
from siri.models.unapproved_key_access_error import UnapprovedKeyAccessError
from siri.models.unapproved_key_access_structure import (
    UnapprovedKeyAccessStructure,
)
from siri.models.undefined_reason import UndefinedReason
from siri.models.unknown_endpoint_error import UnknownEndpointError
from siri.models.unknown_endpoint_error_structure import (
    UnknownEndpointErrorStructure,
)
from siri.models.unknown_extensions_error import UnknownExtensionsError
from siri.models.unknown_extensions_error_structure import (
    UnknownExtensionsErrorStructure,
)
from siri.models.unknown_participant_error import UnknownParticipantError
from siri.models.unknown_participant_error_structure import (
    UnknownParticipantErrorStructure,
)
from siri.models.unknown_reason import UnknownReason
from siri.models.unknown_subscriber_error import UnknownSubscriberError
from siri.models.unknown_subscriber_error_structure import (
    UnknownSubscriberErrorStructure,
)
from siri.models.unknown_subscription_error import UnknownSubscriptionError
from siri.models.unknown_subscription_error_structure import (
    UnknownSubscriptionErrorStructure,
)
from siri.models.update_method_enum import UpdateMethodEnum
from siri.models.urgency_enum import UrgencyEnum
from siri.models.url_link import UrlLink
from siri.models.url_link_type_enum import UrlLinkTypeEnum
from siri.models.user_need_structure import UserNeedStructure
from siri.models.validity import Validity
from siri.models.validity_condition_structure import ValidityConditionStructure
from siri.models.validity_conditions_structure import (
    ValidityConditionsStructure,
)
from siri.models.validity_status_enum import ValidityStatusEnum
from siri.models.value_set import ValueSet
from siri.models.value_set_structure import ValueSetStructure
from siri.models.values_structure import ValuesStructure
from siri.models.variable_message_sign_setting import (
    VariableMessageSignSetting,
)
from siri.models.vector import Vector
from siri.models.vector_type import VectorType
from siri.models.vehicle import Vehicle
from siri.models.vehicle_activity_cancellation_structure import (
    VehicleActivityCancellationStructure,
)
from siri.models.vehicle_activity_structure import VehicleActivityStructure
from siri.models.vehicle_at_stop import VehicleAtStop
from siri.models.vehicle_characteristics import VehicleCharacteristics
from siri.models.vehicle_detecting_structure import VehicleDetectingStructure
from siri.models.vehicle_detection_time import VehicleDetectionTime
from siri.models.vehicle_equipment_enum import VehicleEquipmentEnum
from siri.models.vehicle_feature import VehicleFeature
from siri.models.vehicle_feature_ref_structure import (
    VehicleFeatureRefStructure,
)
from siri.models.vehicle_features_delivery import VehicleFeaturesDelivery
from siri.models.vehicle_features_delivery_structure import (
    VehicleFeaturesDeliveryStructure,
)
from siri.models.vehicle_features_request import VehicleFeaturesRequest
from siri.models.vehicle_features_request_structure import (
    VehicleFeaturesRequestStructure,
)
from siri.models.vehicle_features_structure import VehicleFeaturesStructure
from siri.models.vehicle_headway import VehicleHeadway
from siri.models.vehicle_in_formation_status_enumeration import (
    VehicleInFormationStatusEnumeration,
)
from siri.models.vehicle_in_formation_status_structure import (
    VehicleInFormationStatusStructure,
)
from siri.models.vehicle_journey_ref import VehicleJourneyRef
from siri.models.vehicle_journey_ref_structure import (
    VehicleJourneyRefStructure,
)
from siri.models.vehicle_mode import VehicleMode
from siri.models.vehicle_modes_of_transport_enumeration import (
    VehicleModesOfTransportEnumeration,
)
from siri.models.vehicle_monitor_permission_structure import (
    VehicleMonitorPermissionStructure,
)
from siri.models.vehicle_monitoring_answer import VehicleMonitoringAnswer
from siri.models.vehicle_monitoring_capabilities_request import (
    VehicleMonitoringCapabilitiesRequest,
)
from siri.models.vehicle_monitoring_capabilities_response import (
    VehicleMonitoringCapabilitiesResponse,
)
from siri.models.vehicle_monitoring_capabilities_response_structure import (
    VehicleMonitoringCapabilitiesResponseStructure,
)
from siri.models.vehicle_monitoring_capability_request_policy_structure import (
    VehicleMonitoringCapabilityRequestPolicyStructure,
)
from siri.models.vehicle_monitoring_deliveries_structure import (
    VehicleMonitoringDeliveriesStructure,
)
from siri.models.vehicle_monitoring_delivery import VehicleMonitoringDelivery
from siri.models.vehicle_monitoring_delivery_structure import (
    VehicleMonitoringDeliveryStructure,
)
from siri.models.vehicle_monitoring_detail_enumeration import (
    VehicleMonitoringDetailEnumeration,
)
from siri.models.vehicle_monitoring_permissions import (
    VehicleMonitoringPermissions,
)
from siri.models.vehicle_monitoring_ref_structure import (
    VehicleMonitoringRefStructure,
)
from siri.models.vehicle_monitoring_request_1 import VehicleMonitoringRequest1
from siri.models.vehicle_monitoring_request_2 import VehicleMonitoringRequest2
from siri.models.vehicle_monitoring_request_policy_group_maximum_number_of_calls import (
    VehicleMonitoringRequestPolicyGroupMaximumNumberOfCalls,
)
from siri.models.vehicle_monitoring_request_structure import (
    VehicleMonitoringRequestStructure,
)
from siri.models.vehicle_monitoring_service_capabilities import (
    VehicleMonitoringServiceCapabilities,
)
from siri.models.vehicle_monitoring_service_capabilities_structure import (
    VehicleMonitoringServiceCapabilitiesStructure,
)
from siri.models.vehicle_monitoring_service_permission_structure import (
    VehicleMonitoringServicePermissionStructure,
)
from siri.models.vehicle_monitoring_subscription_request import (
    VehicleMonitoringSubscriptionRequest,
)
from siri.models.vehicle_monitoring_subscription_structure import (
    VehicleMonitoringSubscriptionStructure,
)
from siri.models.vehicle_obstruction import VehicleObstruction
from siri.models.vehicle_obstruction_type_enum import (
    VehicleObstructionTypeEnum,
)
from siri.models.vehicle_occupancy_structure import VehicleOccupancyStructure
from siri.models.vehicle_orientation_relative_to_quay import (
    VehicleOrientationRelativeToQuay,
)
from siri.models.vehicle_ref import VehicleRef
from siri.models.vehicle_ref_structure import VehicleRefStructure
from siri.models.vehicle_speed import VehicleSpeed
from siri.models.vehicle_status_enum import VehicleStatusEnum
from siri.models.vehicle_status_enumeration import VehicleStatusEnumeration
from siri.models.vehicle_stopping_place_ref_structure import (
    VehicleStoppingPlaceRefStructure,
)
from siri.models.vehicle_stopping_position_ref_structure import (
    VehicleStoppingPositionRefStructure,
)
from siri.models.vehicle_type_enum import VehicleTypeEnum
from siri.models.vehicle_type_group_facilities import (
    VehicleTypeGroupFacilities,
)
from siri.models.vehicle_type_properties_group_maximum_passenger_capacities import (
    VehicleTypePropertiesGroupMaximumPassengerCapacities,
)
from siri.models.vehicle_usage_enum import VehicleUsageEnum
from siri.models.vehicle_work_assignment import VehicleWorkAssignment
from siri.models.verification_status import VerificationStatus
from siri.models.verification_status_enumeration import (
    VerificationStatusEnumeration,
)
from siri.models.version_ref import VersionRef
from siri.models.version_ref_structure import VersionRefStructure
from siri.models.versioned_object_structure import VersionedObjectStructure
from siri.models.via_name import ViaName
from siri.models.via_name_structure import ViaNameStructure
from siri.models.via_ref import ViaRef
from siri.models.visibility import Visibility
from siri.models.visibility_information import VisibilityInformation
from siri.models.visit_number import VisitNumber
from siri.models.visual_signs_available import VisualSignsAvailable
from siri.models.vms_fault_enum import VmsFaultEnum
from siri.models.vms_type_enum import VmsTypeEnum
from siri.models.wait_prolonged_departure_structure import (
    WaitProlongedDepartureStructure,
)
from siri.models.water_submode import WaterSubmode
from siri.models.water_submodes_of_transport_enumeration import (
    WaterSubmodesOfTransportEnumeration,
)
from siri.models.weather_related_road_condition_type_enum import (
    WeatherRelatedRoadConditionTypeEnum,
)
from siri.models.weather_related_road_conditions import (
    WeatherRelatedRoadConditions,
)
from siri.models.weather_value import WeatherValue
from siri.models.week_of_month_enum import WeekOfMonthEnum
from siri.models.wheelchair_access import WheelchairAccess
from siri.models.width_characteristic import WidthCharacteristic
from siri.models.will_wait_structure import WillWaitStructure
from siri.models.wind import Wind
from siri.models.wind_information import WindInformation
from siri.models.winter_driving_management import WinterDrivingManagement
from siri.models.winter_equipment_management_type_enum import (
    WinterEquipmentManagementTypeEnum,
)
from siri.models.workflow_status_enumeration import WorkflowStatusEnumeration
from siri.models.ws_service_request_info_structure import (
    WsServiceRequestInfoStructure,
)
from siri.models.ws_subscription_request_info_structure import (
    WsSubscriptionRequestInfoStructure,
)
from siri.models.zone_projection import ZoneProjection
from siri.models.zone_projection_structure import ZoneProjectionStructure
from siri.models.zone_ref_structure import ZoneRefStructure

__all__ = [
    "AbnormalTraffic",
    "AbnormalTrafficTypeEnum",
    "AbstractAssociationRole",
    "AbstractCallStructure",
    "AbstractCapabilitiesStructure",
    "AbstractControlActionHeaderStructure",
    "AbstractCurve",
    "AbstractCurveType",
    "AbstractDiscoveryDelivery",
    "AbstractDiscoveryDeliveryStructure",
    "AbstractDiscoveryRequest",
    "AbstractDiscoveryRequestStructure",
    "AbstractDistributorItemStructure",
    "AbstractEquipmentStructure",
    "AbstractFeederItemStructure",
    "AbstractFunctionalServiceCapabilitiesRequest",
    "AbstractFunctionalServiceCapabilitiesResponse",
    "AbstractFunctionalServiceDelivery",
    "AbstractFunctionalServiceRequest",
    "AbstractFunctionalServiceRequestStructure",
    "AbstractFunctionalServiceSubscriptionRequest",
    "AbstractGeometricPrimitive",
    "AbstractGeometricPrimitiveType",
    "AbstractGeometry",
    "AbstractGeometryType",
    "AbstractGml",
    "AbstractGmltype",
    "AbstractIdentifiedItemStructure",
    "AbstractInlineProperty",
    "AbstractItemStructure",
    "AbstractMemberType",
    "AbstractMetadataPropertyType",
    "AbstractMonitoredCallStructure",
    "AbstractNotificationStructure",
    "AbstractObject",
    "AbstractPermissionStructure",
    "AbstractProjection",
    "AbstractReference",
    "AbstractReferencingItemStructure",
    "AbstractRequest",
    "AbstractRequestStructure",
    "AbstractRequiredIdentifiedItemStructure",
    "AbstractRequiredReferencingItemStructure",
    "AbstractResponse",
    "AbstractRing",
    "AbstractRingPropertyType",
    "AbstractRingType",
    "AbstractServiceCapabilitiesResponseStructure",
    "AbstractServiceDeliveryStructure",
    "AbstractServiceJourneyInterchangeStructure",
    "AbstractServiceRequest",
    "AbstractServiceRequestStructure",
    "AbstractSituationElementStructure",
    "AbstractStrictAssociationRole",
    "AbstractSubscriptionRequestStructure",
    "AbstractSubscriptionStructure",
    "AbstractSurface",
    "AbstractSurfaceType",
    "AbstractTopicPermissionStructure",
    "AbstractTrackedRequest",
    "AccessFacility",
    "AccessFacilityEnumeration",
    "AccessLinkRef",
    "AccessLinkRefStructure",
    "AccessModesEnumeration",
    "AccessNotAllowedError",
    "AccessNotAllowedErrorStructure",
    "AccessPathLinkRefStructure",
    "AccessSpaceRefStructure",
    "AccessibilityAssessmentStructure",
    "AccessibilityEnumeration",
    "AccessibilityFeatureEnumeration1",
    "AccessibilityFeatureEnumeration2",
    "AccessibilityLimitationStructure",
    "AccessibilityNeedsFilterStructure",
    "AccessibilityStructure",
    "Accident",
    "AccidentCauseEnum",
    "AccidentTypeEnum",
    "AccommodationFacility",
    "AccommodationFacilityEnumeration",
    "ActionDataStructure",
    "ActionStatusEnumeration",
    "ActionsStructure",
    "Activity",
    "ActualArrivalTime",
    "ActualDepartureTime",
    "ActualHeadwayInterval",
    "AdministrativeAreaRefStructure",
    "AdministrativeAreaRefsStructure",
    "AdministrativeAreaVersionedRefStructure",
    "AdministratorRefStructure",
    "AdministratorVersionedRefStructure",
    "AdviceRefStructure",
    "AdviceTypeEnumeration",
    "AffectedCallStructure",
    "AffectedConnectionLinkStructure",
    "AffectedFacilityStructure",
    "AffectedInterchangeStructure",
    "AffectedLineStructure",
    "AffectedLineWithoutStopStructure",
    "AffectedModesStructure",
    "AffectedNetworkStructure",
    "AffectedOperatorStructure",
    "AffectedPathLinkStructure",
    "AffectedPlaceStructure",
    "AffectedRoadStructure",
    "AffectedRoadsStructure",
    "AffectedRouteStructure",
    "AffectedSectionStructure",
    "AffectedStopPlaceComponentStructure",
    "AffectedStopPlaceElementStructure",
    "AffectedStopPlaceStructure",
    "AffectedStopPlaceWithoutLineStructure",
    "AffectedStopPointStructure",
    "AffectedStopPointWithoutLineStructure",
    "AffectedVehicleJourneyStructure",
    "AffectedVehicleStructure",
    "AffectsScopeStructure",
    "AimedArrivalTime",
    "AimedArrivalTimeOfFeeder",
    "AimedDepartureTime",
    "AimedDepartureTimeOfDistributor",
    "AimedFlexibleArea",
    "AimedFlexibleAreaRef",
    "AimedHeadwayInterval",
    "AimedLatestPassengerAccessTime",
    "AimedLocationName",
    "AirSubmode",
    "AirSubmodesOfTransportEnumeration",
    "AlertCarea",
    "AlertCause",
    "AlertCauseEnumeration",
    "AlertCdirection",
    "AlertCdirectionEnum",
    "AlertClinear",
    "AlertClinearByCode",
    "AlertClocation",
    "AlertCmethod2Linear",
    "AlertCmethod2Point",
    "AlertCmethod2PrimaryPointLocation",
    "AlertCmethod2SecondaryPointLocation",
    "AlertCmethod4Linear",
    "AlertCmethod4Point",
    "AlertCmethod4PrimaryPointLocation",
    "AlertCmethod4SecondaryPointLocation",
    "AlertCpoint",
    "AliasStructure",
    "AllFacilitiesFeatureStructure",
    "AllModesEnumeration",
    "AllocatedStopPoint",
    "AllowAll",
    "AllowedResourceUsageExceededError",
    "AllowedResourceUsageExceededErrorStructure",
    "AnimalPresenceObstruction",
    "AnimalPresenceTypeEnum",
    "AnnotatedConnectionLinkRef",
    "AnnotatedConnectionLinkStructure",
    "AnnotatedDestinationStructure",
    "AnnotatedFacilityStructure",
    "AnnotatedLineRef",
    "AnnotatedLineStructure",
    "AnnotatedStopPointRef",
    "AnnotatedStopPointStructure",
    "Area",
    "AreaDestination",
    "AreaOfInterestEnum",
    "ArrivalBoardingActivity",
    "ArrivalBoardingActivityEnumeration",
    "ArrivalCancellationReason",
    "ArrivalFormationAssignment",
    "ArrivalOperatorRefs",
    "ArrivalOrientationRelativeToQuay",
    "ArrivalPlatformName",
    "ArrivalProximityText",
    "ArrivalStatus",
    "AssistanceFacility",
    "AssistanceFacilityEnumeration",
    "AssociationName",
    "AssociationRoleType",
    "AudibleSignalsAvailable",
    "AudienceEnumeration",
    "AuthenticatedRequest",
    "AuthenticatedRequestStructure",
    "AuthorityOperation",
    "AuthorityOperationTypeEnum",
    "AuthorityRefStructure",
    "AxleSpacing",
    "AxleWeight",
    "BasicDataValue",
    "BeyondDataHorizon",
    "BeyondDataHorizonErrorStructure",
    "BlockRefStructure",
    "BlockingStructure",
    "BoardingPositionRefStructure1",
    "BoardingPositionRefStructure2",
    "BoardingStructure",
    "BookingStatusEnumeration",
    "BookingStatusType",
    "BoundingBoxStructure",
    "BrandingRefStructure",
    "BrandingStructure",
    "BusSubmode",
    "BusSubmodesOfTransportEnumeration",
    "CallCancellationActionStructure",
    "CallStatusEnumeration",
    "CancelledConnection",
    "CapabilitiesRequest",
    "CapabilitiesRequestStructure",
    "CapabilitiesResponse",
    "CapabilitiesResponseStructure",
    "CapabilityAccessControlStructure",
    "CapabilityGeneralInteractionStructure",
    "CapabilityNotSupportedError",
    "CapabilityNotSupportedErrorStructure",
    "CapabilityRefStructure",
    "CapabilityRequestPolicyStructure",
    "CapabilitySubscriptionPolicyStructure",
    "CarParkConfigurationEnum",
    "CarParkStatusEnum",
    "CarParks",
    "CarriagewayEnum",
    "CasualtiesStructure",
    "CatalogueReference",
    "Cause",
    "CauseTypeEnum",
    "ChangeModelEnumeration",
    "ChangeOfJourneyTiming",
    "ChangeOfJourneyTimingTypeEnumeration",
    "ChangeOfStopPointStatus",
    "ChangedFlagEnum",
    "ChangedPoints",
    "CheckConnectionLinkRef",
    "CheckLineRef",
    "CheckMonitoringRef",
    "CheckOperatorRef",
    "CheckPointProcessEnumeration",
    "CheckPointRefStructure",
    "CheckPointServiceEnumeration",
    "CheckPointStructure",
    "CheckStatusAnswer",
    "CheckStatusPayloadGroupErrorCondition",
    "CheckStatusRequest1",
    "CheckStatusRequest2",
    "CheckStatusRequestStructure",
    "CheckStatusResponse",
    "CheckStatusResponseBodyStructure",
    "CheckStatusResponseStructure",
    "CircularAreaStructure",
    "ClassifierGroupSecondaryReasons",
    "ClearDownRefStructure",
    "ClosedTimeRangeStructure",
    "ClosedTimestampRangeStructure",
    "CoachSubmode",
    "CoachSubmodesOfTransportEnumeration",
    "CodeListType",
    "CodeOrNilReasonListType",
    "CodeType",
    "CodeWithAuthorityType",
    "Comment",
    "CommunicationsTransportMethodEnumeration",
    "ComparisonOperatorEnum",
    "ComplianceOptionEnum",
    "CompoundTrain",
    "CompoundTrainRef",
    "CompoundTrainRefStructure",
    "CompoundTrainStructure",
    "CompressionMethodEnumeration",
    "ComputationMethodEnum",
    "Condition",
    "Conditions",
    "ConfidentialityValueEnum",
    "CongestionEnumeration",
    "ConnectingJourneyFilterStructure",
    "ConnectingJourneyRefStructure",
    "ConnectingTimeFilterStructure",
    "ConnectionCapabilityAccessControlStructure",
    "ConnectionDirectionEnumeration",
    "ConnectionLinkPermissionStructure",
    "ConnectionLinkPermissions",
    "ConnectionLinkRef",
    "ConnectionLinkRefStructure",
    "ConnectionLinksDelivery",
    "ConnectionLinksDeliveryStructure",
    "ConnectionLinksDetailEnumeration",
    "ConnectionLinksDiscoveryAnswer",
    "ConnectionLinksDiscoveryRequest",
    "ConnectionLinksDiscoveryRequestStructure",
    "ConnectionLinksRequest",
    "ConnectionMonitoringAnswer",
    "ConnectionMonitoringCapabilitiesRequest",
    "ConnectionMonitoringCapabilitiesResponse",
    "ConnectionMonitoringCapabilitiesResponseStructure",
    "ConnectionMonitoringCapabilityRequestPolicyStructure",
    "ConnectionMonitoringDeliveriesStructure",
    "ConnectionMonitoringDetailEnumeration",
    "ConnectionMonitoringDistributorDelivery",
    "ConnectionMonitoringDistributorDeliveryStructure",
    "ConnectionMonitoringFeederDelivery",
    "ConnectionMonitoringFeederDeliveryStructure",
    "ConnectionMonitoringPermissions",
    "ConnectionMonitoringRequest1",
    "ConnectionMonitoringRequest2",
    "ConnectionMonitoringRequestStructure",
    "ConnectionMonitoringServiceCapabilities",
    "ConnectionMonitoringServiceCapabilitiesStructure",
    "ConnectionMonitoringSubscriptionRequest",
    "ConnectionMonitoringSubscriptionRequestStructure",
    "ConnectionServicePermissionStructure",
    "ConnectionTimetableAnswer",
    "ConnectionTimetableCapabilitiesRequest",
    "ConnectionTimetableCapabilitiesResponse",
    "ConnectionTimetableCapabilitiesResponseStructure",
    "ConnectionTimetableCapabilityRequestPolicyStructure",
    "ConnectionTimetableDeliveriesStructure",
    "ConnectionTimetableDelivery",
    "ConnectionTimetableDeliveryStructure",
    "ConnectionTimetableRequest1",
    "ConnectionTimetableRequest2",
    "ConnectionTimetableRequestStructure",
    "ConnectionTimetableServiceCapabilities",
    "ConnectionTimetableServiceCapabilitiesStructure",
    "ConnectionTimetableSubscriptionRequest",
    "ConnectionTimetableSubscriptionStructure",
    "ConsequenceContentStructure",
    "ConsequenceRef",
    "ConsequenceRefStructure",
    "ConstructionWorkTypeEnum",
    "ConstructionWorks",
    "ConsumerRequestEndpointStructure",
    "ConsumerResponseEndpointStructure",
    "ContentTypeEnumeration",
    "ContentUriStructure",
    "ContextStructure",
    "ContextualisedConnectionLinkStructure",
    "ContextualisedRequestStructure",
    "ControlActionAnswer",
    "ControlActionCapabilitiesRequest",
    "ControlActionCapabilitiesResponse",
    "ControlActionCapabilitiesResponseStructure",
    "ControlActionCapabilityRequestPolicyStructure",
    "ControlActionCode",
    "ControlActionDeliveriesStructure",
    "ControlActionDelivery",
    "ControlActionDeliveryStructure",
    "ControlActionFilterStructure",
    "ControlActionMultipleRequest",
    "ControlActionMultipleRequestStructure",
    "ControlActionPayloadGroupControlActions",
    "ControlActionPayloadGroupDriverMessages",
    "ControlActionPayloadGroupGroupsOfControlActions",
    "ControlActionPayloadGroupRevokedControlActions",
    "ControlActionPayloadGroupVehicleDetectings",
    "ControlActionPermissions",
    "ControlActionReason",
    "ControlActionReasonCategory",
    "ControlActionRef",
    "ControlActionRefStructure",
    "ControlActionRequest1",
    "ControlActionRequest2",
    "ControlActionRequestStructure",
    "ControlActionServiceCapabilities",
    "ControlActionServiceCapabilitiesStructure",
    "ControlActionServicePermissionStructure",
    "ControlActionStructure",
    "ControlActionSubscriptionRequest",
    "ControlActionSubscriptionStructure",
    "ControlActionTopicGroupLines",
    "ControlActionVersion",
    "CoordinatesStructure",
    "CoordinatesType",
    "CountedFeatureUnitEnumeration",
    "CountingTrendEnumeration",
    "CountingTypeEnumeration",
    "CountryEnum",
    "CountryRefStructure",
    "CourseOfJourneyRefStructure",
    "CurveArrayPropertyType",
    "CurveProperty",
    "CurvePropertyType",
    "D2LogicalModel",
    "D2LogicalModel1",
    "DangerousGoodsRegulationsEnum",
    "DataFrameRefStructure",
    "DataManagedObjectStructure",
    "DataNameSpacesStructure",
    "DataReadyAcknowledgement",
    "DataReadyNotification",
    "DataReadyRequestStructure",
    "DataReadyResponseStructure",
    "DataReceivedAcknowledgement",
    "DataReceivedPayloadGroupErrorCondition",
    "DataReceivedResponseStructure",
    "DataSupplyAnswer",
    "DataSupplyRequest1",
    "DataSupplyRequest2",
    "DataSupplyRequestBodyStructure",
    "DataSupplyRequestStructure",
    "DatedCall",
    "DatedCallRef",
    "DatedCallStructure",
    "DatedJourneyPartInfoStructure",
    "DatedTimetableVersionFrame",
    "DatedTimetableVersionFrameStructure",
    "DatedTrainOperationalInfoGroupJourneyParts",
    "DatedTrainOperationalInfoGroupTrainNumbers",
    "DatedVehicleJourney",
    "DatedVehicleJourneyIndirectRefStructure",
    "DatedVehicleJourneyRef",
    "DatedVehicleJourneyRefStructure",
    "DatedVehicleJourneyStructure",
    "DatexPictogramEnum",
    "DayEnum",
    "DayType",
    "DayTypeEnumeration",
    "DayWeekMonth",
    "DaysOfWeekEnumerationx",
    "DefaultCodeSpace",
    "DefaultedTextStructure",
    "DelayBandEnum",
    "DelayBandEnumeration",
    "Delays",
    "DelaysStructure",
    "DelaysTypeEnum",
    "DeleteSubscriptionAnswer",
    "DeleteSubscriptionRequest",
    "DeliveryMethodEnumeration",
    "DeliveryVariantStructure",
    "DenyReasonEnum",
    "DepartureBoardingActivity",
    "DepartureBoardingActivityEnumeration",
    "DepartureCancellationReason",
    "DepartureFormationAssignment",
    "DepartureOperatorRefs",
    "DepartureOrientationRelativeToQuay",
    "DeparturePlatformName",
    "DepartureProximityText",
    "DepartureStatus",
    "DescriptionContentStructure",
    "DescriptionGroupImages",
    "DescriptionGroupInfoLinks",
    "DescriptionReference",
    "Destination",
    "DestinationAbstract",
    "DestinationName",
    "DestinationRef",
    "DestinationRefStructure",
    "DestinationStructure",
    "DirectPositionListType",
    "DirectPositionType",
    "Direction",
    "DirectionCompassEnum",
    "DirectionEnum",
    "DirectionRefStructure",
    "DirectionStructure",
    "DistributorDepartureCancellationStructure",
    "DistributorDepartureStopRef",
    "DistributorRef",
    "DistributorStopOrder",
    "DistributorVisitNumber",
    "DisturbanceActivity",
    "DisturbanceActivityTypeEnum",
    "DriverMessageStructure",
    "DriverRefStructure",
    "DrivingConditionTypeEnum",
    "DurationContentStructure",
    "EasementsStructure",
    "ElaboratedData",
    "ElaboratedDataPublication",
    "EmptyType",
    "EncumbranceEnumeration",
    "EndTimePrecisionEnumeration",
    "EndTimeStatusEnumeration",
    "EndpointDeniedAccessError",
    "EndpointDeniedAccessStructure",
    "EndpointNotAvailableAccessError",
    "EndpointNotAvailableAccessStructure",
    "EntranceToVehicleRef",
    "EntranceToVehicleRefStructure",
    "EntryQualifierStructure",
    "Envelope",
    "EnvelopeType",
    "EnvironmentReason",
    "EnvironmentSubReason",
    "EnvironmentalObstruction",
    "EnvironmentalObstructionTypeEnum",
    "EquipmentAvailabilityStructure",
    "EquipmentOrSystemFault",
    "EquipmentOrSystemFaultTypeEnum",
    "EquipmentOrSystemTypeEnum",
    "EquipmentReason",
    "EquipmentRefStructure",
    "EquipmentStatusEnumeration",
    "EquipmentSubReason",
    "EquipmentTypeRefStructure",
    "ErrorCode",
    "ErrorCodeStructure",
    "ErrorCondition",
    "ErrorConditionElement",
    "ErrorConditionElementStructure",
    "ErrorConditionStructure",
    "ErrorDescriptionStructure",
    "EscalatorFreeAccess",
    "EstimatedCall",
    "EstimatedCallStructure",
    "EstimatedServiceJourneyInterchange",
    "EstimatedServiceJourneyInterchangeStructure",
    "EstimatedTimetableAnswer",
    "EstimatedTimetableCapabilitiesRequest",
    "EstimatedTimetableCapabilitiesResponse",
    "EstimatedTimetableCapabilitiesResponseStructure",
    "EstimatedTimetableCapabilityRequestPolicyStructure",
    "EstimatedTimetableDeliveriesStructure",
    "EstimatedTimetableDelivery",
    "EstimatedTimetableDeliveryStructure",
    "EstimatedTimetableDetailEnumeration",
    "EstimatedTimetablePermissions",
    "EstimatedTimetableRequest1",
    "EstimatedTimetableRequest2",
    "EstimatedTimetableRequestStructure",
    "EstimatedTimetableServiceCapabilities",
    "EstimatedTimetableServiceCapabilitiesStructure",
    "EstimatedTimetableSubscriptionRequest",
    "EstimatedTimetableSubscriptionStructure",
    "EstimatedTimetableTopicGroupLines",
    "EstimatedVehicleJourney",
    "EstimatedVehicleJourneyStructure",
    "EstimatedVersionFrameStructure",
    "Exchange",
    "ExpectedArrivalTime",
    "ExpectedDepartureCapacities",
    "ExpectedDepartureOccupancy",
    "ExpectedDepartureTime",
    "ExpectedHeadwayInterval",
    "ExpectedLatestPassengerAccessTime",
    "ExtensionType",
    "Extensions1",
    "Extensions2",
    "ExtensionsStructure",
    "Exterior",
    "ExternalReferencing",
    "ExtraCall",
    "ExtraConnection",
    "ExtraInterchange",
    "FacilityAccessibilityGroupLimitations",
    "FacilityAccessibilityGroupSuitabilities",
    "FacilityCategoryEnumeration",
    "FacilityChangeElement",
    "FacilityChangeStructure",
    "FacilityCondition",
    "FacilityConditionElement",
    "FacilityConditionStructure",
    "FacilityDelivery",
    "FacilityDeliveryStructure",
    "FacilityDetailEnumeration",
    "FacilityLocationStructure",
    "FacilityMonitoringAnswer",
    "FacilityMonitoringCapabilitiesRequest",
    "FacilityMonitoringCapabilitiesResponse",
    "FacilityMonitoringCapabilitiesResponseStructure",
    "FacilityMonitoringDeliveriesStructure",
    "FacilityMonitoringDelivery",
    "FacilityMonitoringDeliveryStructure",
    "FacilityMonitoringPermissions",
    "FacilityMonitoringRequest1",
    "FacilityMonitoringRequest2",
    "FacilityMonitoringRequestStructure",
    "FacilityMonitoringServiceCapabilities",
    "FacilityMonitoringServiceCapabilitiesStructure",
    "FacilityMonitoringServicePermissionStructure",
    "FacilityMonitoringSubscriptionRequest",
    "FacilityMonitoringSubscriptionStructure",
    "FacilityRef",
    "FacilityRefStructure",
    "FacilityRequest",
    "FacilityRequestStructure",
    "FacilityStatusEnumeration",
    "FacilityStatusStructure",
    "FacilityStructure",
    "FareClass",
    "FareClassEnumeration",
    "FareClassFacility",
    "FareClassFacilityEnumeration",
    "FareClasses",
    "FeatureIdRefStructure",
    "FeatureRef",
    "FeatureRefStructure1",
    "FeatureRefStructure2",
    "FeederArrivalStopRef",
    "FeederItem",
    "FeederRef",
    "FeederStopOrder",
    "FeederVisitNumber",
    "FilterByConnectionLinkRef",
    "FilterByDestination",
    "FilterByDirectionRef",
    "FilterByFacilityRef",
    "FilterByInterchangeRef",
    "FilterByLineRef",
    "FilterByMonitoringRef",
    "FilterByOperatorRef",
    "FilterByProductCategoryRef",
    "FilterByStopPointRef",
    "FilterByValidityPeriod",
    "FilterByVehicleJourneyRef",
    "FilterByVehicleMode",
    "FilterByVehicleRef",
    "FilterExitManagement",
    "FilterReference",
    "FirstOrLastJourney",
    "FirstOrLastJourneyEnumeration",
    "FlexibleAreaRefStructure",
    "FlexibleAreaStructure",
    "FlexibleJourneyActivation",
    "FormationAssignmentStructure",
    "FormationChangeEnumeration",
    "FormationCondition",
    "FormationConditionStructure",
    "FormationStatusStructure",
    "FramedVehicleJourneyRefStructure",
    "FromServiceJourneyInterchangeStructure",
    "FuelTypeEnum",
    "FunicularSubmode",
    "FunicularSubmodesOfTransportEnumeration",
    "GeneralInstructionToRoadUsers",
    "GeneralInstructionToRoadUsersTypeEnum",
    "GeneralMessage",
    "GeneralMessageAnswer",
    "GeneralMessageCancellation",
    "GeneralMessageCapabilitiesRequest",
    "GeneralMessageCapabilitiesResponse",
    "GeneralMessageCapabilitiesResponseStructure",
    "GeneralMessageCapabilityAccessControlStructure",
    "GeneralMessageDeliveriesStructure",
    "GeneralMessageDelivery",
    "GeneralMessageDeliveryStructure",
    "GeneralMessagePermissions",
    "GeneralMessageRequest1",
    "GeneralMessageRequest2",
    "GeneralMessageRequestStructure",
    "GeneralMessageServiceCapabilities",
    "GeneralMessageServiceCapabilitiesStructure",
    "GeneralMessageServicePermissionStructure",
    "GeneralMessageSubscriptionRequest",
    "GeneralMessageSubscriptionStructure",
    "GeneralNetworkManagement",
    "GeneralNetworkManagementTypeEnum",
    "GeneralObstruction",
    "GenericPublication",
    "GenericSituationRecord",
    "GeometricPrimitivePropertyType",
    "GeometryArrayPropertyType",
    "GeometryPropertyType",
    "GetCapabilitiesAnswer",
    "GetCapabilitiesRequest",
    "GmlProfileSchema",
    "GrossWeightCharacteristic",
    "GroupOfLinesRefStructure",
    "GroupOfLocations",
    "GroupOfLocationsByReference",
    "GroupOfNonOrderedLocations",
    "GroupOfPeopleInvolved",
    "GroupOfVehiclesInvolved",
    "GroupReservationStructure",
    "GuideDogAccess",
    "HalfOpenTimeRangeStructure1",
    "HalfOpenTimeRangeStructure2",
    "HalfOpenTimestampInputRangeStructure",
    "HalfOpenTimestampOutputRangeStructure",
    "HazardousMaterials",
    "HeaderInformation",
    "HeartbeatNotification",
    "HeartbeatNotificationStructure",
    "HeaviestAxleWeightCharacteristic",
    "HeightCharacteristic",
    "HireFacility",
    "HireFacilityEnumeration",
    "HolidayTypeEnumerationx",
    "Humidity",
    "HumidityInformation",
    "IanaCountryTldEnumeration",
    "Identifier",
    "ImageContentEnumeration",
    "ImageStructure",
    "Impact",
    "IncludeInterchanges",
    "IncludeJourneyRelations",
    "IncludeTrainFormations",
    "IncludeTranslations",
    "IncludedSituationExchangeDelivery",
    "IndividualVehicleMeasurements",
    "InfoChannel",
    "InfoChannelDelivery",
    "InfoChannelDeliveryStructure",
    "InfoChannelDiscoveryRequestStructure",
    "InfoChannelPermissionStructure",
    "InfoChannelRefStructure",
    "InfoChannelRequest",
    "InfoChannelStructure",
    "InfoLink",
    "InfoLinkStructure1",
    "InfoLinkStructure2",
    "InfoLinksStructure",
    "InfoMessageCancellationStructure",
    "InfoMessageRefStructure",
    "InfoMessageStructure",
    "InformationStatusEnum",
    "InfrastructureDamageObstruction",
    "InfrastructureDamageTypeEnum",
    "InjuryStatusTypeEnum",
    "InlinePropertyType",
    "InstalledEquipmentStructure",
    "InterchangeCode",
    "InterchangeJourneyStructure",
    "InterchangeRef",
    "InterchangeRefStructure",
    "InterchangeStatusEnumeration",
    "InterchangeStatusType",
    "Interior",
    "InternationalIdentifier",
    "InvalidDataReferencesError",
    "InvalidDataReferencesErrorStructure",
    "InvolvementRolesEnum",
    "ItemRefStructure",
    "Itinerary",
    "JourneyCancellation",
    "JourneyCreation",
    "JourneyEndStructure",
    "JourneyFormationGroupCompoundTrains",
    "JourneyFormationGroupTrainElements",
    "JourneyFormationGroupTrains",
    "JourneyNote",
    "JourneyPartInfoStructure",
    "JourneyPartRefStructure",
    "JourneyPatternModification",
    "JourneyPatternRef",
    "JourneyPatternRefStructure",
    "JourneyPlaceRefStructure",
    "JourneyRelationInfoGroupJourneyParts",
    "JourneyRelationStructure",
    "JourneyRelationTypeEnumeration",
    "JourneyRelationsStructure",
    "JourneyStartStructure",
    "KeyList",
    "KeyListStructure",
    "KeyValueStructure",
    "LaneEnum",
    "LangValue",
    "LengthCharacteristic",
    "LevelRefStructure",
    "LifeCycleManagement",
    "LiftFreeAccess",
    "LimitationRefStructure",
    "LineDirectionStructure",
    "LinePermissionStructure",
    "LinePermissions",
    "LineRef",
    "LineRefStructure",
    "LineShapeStructure",
    "LineString",
    "LineStringType",
    "Linear",
    "LinearRing",
    "LinearRingPropertyType",
    "LinearRingType",
    "LinearTrafficView",
    "LinesDelivery",
    "LinesDeliveryStructure",
    "LinesDetailEnumeration",
    "LinesDiscoveryAnswer",
    "LinesDiscoveryRequest",
    "LinesDiscoveryRequestStructure",
    "LinesRequest",
    "LinkContentEnumeration",
    "LinkProjection",
    "LinkProjectionStructure",
    "LoadTypeEnum",
    "LocalService",
    "LocalServiceGroupFeatureRefs",
    "LocalServiceStructure",
    "Location",
    "LocationByReference",
    "LocationCharacteristicsOverride",
    "LocationDescriptorEnum",
    "LocationStructure",
    "LuggageFacility",
    "LuggageFacilityEnumeration",
    "MaintenanceVehicleActionsEnum",
    "MaintenanceVehicles",
    "MaintenanceWorks",
    "ManagedCause",
    "Management",
    "ManualAction",
    "ManualActionStructure",
    "MatrixFaultEnum",
    "MatrixSignSetting",
    "MeasureListType",
    "MeasureOrNilReasonListType",
    "MeasureType",
    "MeasuredDataPublication",
    "MeasuredOrDerivedDataTypeEnum",
    "MeasuredValue",
    "MeasurementSiteRecord",
    "MeasurementSiteTable",
    "MeasurementSiteTablePublication",
    "MeasurementSpecificCharacteristics",
    "MedicalNeedEnumeration",
    "MessageQualifierStructure",
    "MessageRefStructure",
    "MetroSubmode",
    "MetroSubmodesOfTransportEnumeration",
    "MiddleCallStructure",
    "MiscellaneousReason",
    "MiscellaneousSubReason",
    "Mobility",
    "MobilityDisruptionStructure",
    "MobilityEnum",
    "MobilityEnumeration",
    "MobilityFacility",
    "MobilityFacilityEnumeration",
    "ModesStructure",
    "ModificationEnumeration",
    "ModifiedConnection",
    "ModifiedPointInJourneyPattern",
    "MonitoredCallStructure",
    "MonitoredCountingStructure",
    "MonitoredFeederArrival",
    "MonitoredFeederArrivalCancellation",
    "MonitoredFeederArrivalCancellationStructure",
    "MonitoredFeederArrivalStructure",
    "MonitoredStopVisit",
    "MonitoredStopVisitCancellation",
    "MonitoredStopVisitCancellationStructure",
    "MonitoredStopVisitStructure",
    "MonitoredVehicleJourneyStructure",
    "MonitoringCapabilityAccessControlStructure",
    "MonitoringInformationStructure",
    "MonitoringRefStructure",
    "MonitoringTypeEnumeration",
    "MonitoringValidityConditionStructure",
    "MonthOfYearEnum",
    "MultilingualString",
    "MultilingualStringValue",
    "Name",
    "NamespaceTypeRefStructure",
    "NaturalLanguagePlaceNameStructure",
    "NaturalLanguageStringStructure",
    "NavigationPathRef",
    "NavigationPathRefStructure",
    "NetworkContextStructure",
    "NetworkLocation",
    "NetworkManagement",
    "NetworkRefStructure",
    "NetworkStructure",
    "NilReasonEnumerationValue",
    "NoInfoForTopicError",
    "NoInfoForTopicErrorStructure",
    "NonManagedCause",
    "NonRoadEventInformation",
    "NonWeatherRelatedRoadConditionTypeEnum",
    "NonWeatherRelatedRoadConditions",
    "NoteStructure",
    "NotifyByEmailAction",
    "NotifyByEmailActionStructure",
    "NotifyByPagerAction",
    "NotifyByPagerActionStructure",
    "NotifyBySmsAction",
    "NotifyBySmsActionStructure",
    "NotifyUserAction",
    "NotifyUserActionStructure",
    "NuisanceFacility",
    "NuisanceFacilityEnumeration",
    "NumberOfAxlesCharacteristic",
    "Obstruction",
    "ObstructionTypeEnum",
    "Occupancy",
    "OccupancyEnumeration",
    "OffsetDistance",
    "OffsetStructure",
    "OnwardCallStructure",
    "OnwardCallsStructure",
    "OperatingModeEnum",
    "OperationalUnitRefStructure",
    "OperatorAction",
    "OperatorActionOriginEnum",
    "OperatorActionStatusEnum",
    "OperatorPermissionStructure",
    "OperatorPermissions",
    "OperatorRefStructure",
    "OptionalTrafficElementStructure",
    "Order",
    "OrganisationRefStructure",
    "OriginName",
    "OriginRef",
    "OtherError",
    "OtherErrorStructure",
    "OtherPlaceEquipment",
    "OverallPeriod",
    "OverallSeverityEnum",
    "ParameterisedActionStructure",
    "ParametersIgnoredError",
    "ParametersIgnoredErrorStructure",
    "ParkingFacility",
    "ParkingFacilityEnumeration",
    "PartOfJourneyPatternScopeCallsBetweenPoints",
    "PartOfJourneyPatternScopeSelectedCalls",
    "ParticipantRefStructure",
    "PassageBetweenTrainsStructure",
    "PassengerAccessibilityNeedsStructure",
    "PassengerCapacityStructure",
    "PassengerCommsFacility",
    "PassengerCommsFacilityEnumeration",
    "PassengerInformationAction",
    "PassengerInformationActionStructure",
    "PassengerInformationFacility",
    "PassengerInformationFacilityEnumeration",
    "PathJunctionRef",
    "PathJunctionRefStructure",
    "PayloadPublication",
    "Period",
    "PermissionsStructure",
    "PersonCategoryEnum",
    "PersonnelReason",
    "PersonnelSubReason",
    "PerspectiveEnumeration",
    "PlaceEquipmentStructure",
    "PlaceNameStructure",
    "PlacesEnum",
    "PlannedStopAssignmentStructure",
    "Point",
    "Point1",
    "PointArrayPropertyType",
    "PointByCoordinates",
    "PointCoordinates",
    "PointDestination",
    "PointInJourneyPatternRef",
    "PointProjection",
    "PointProjectionStructure",
    "PointProperty",
    "PointPropertyType",
    "PointType",
    "PollutantTypeEnum",
    "PollutionInformation",
    "PollutionMeasurement",
    "Polygon",
    "PolygonType",
    "PoorEnvironmentConditions",
    "PoorEnvironmentTypeEnum",
    "Pos",
    "PosList",
    "PrecipitationDetail",
    "PrecipitationInformation",
    "PrecipitationTypeEnum",
    "PredefinedLocation",
    "PredefinedLocationSet",
    "PredefinedLocationsPublication",
    "Predictability",
    "PredictabilityEnumeration",
    "PredictionInaccurate",
    "PredictionInaccurateReason",
    "PredictionInaccurateReasonEnumeration",
    "PredictionQualityStructure",
    "PredictorsEnumeration",
    "PreviousCallStructure",
    "PreviousCallsStructure",
    "ProbabilityOfOccurrenceEnum",
    "ProducerRequest",
    "ProducerRequestEndpointStructure",
    "ProducerResponseEndpointStructure",
    "ProducerResponseStructure",
    "ProductCategoriesDelivery",
    "ProductCategoriesDeliveryStructure",
    "ProductCategoriesDiscoveryRequestStructure",
    "ProductCategoriesRequest",
    "ProductCategory",
    "ProductCategoryRefStructure",
    "ProductCategoryStructure",
    "ProductionTimetableAnswer",
    "ProductionTimetableCapabilitiesRequest",
    "ProductionTimetableCapabilitiesResponse",
    "ProductionTimetableCapabilitiesResponseStructure",
    "ProductionTimetableCapabilityRequestPolicyStructure",
    "ProductionTimetableDeliveriesStructure",
    "ProductionTimetableDelivery",
    "ProductionTimetableDeliveryStructure",
    "ProductionTimetablePermission",
    "ProductionTimetablePermissions",
    "ProductionTimetableRequest1",
    "ProductionTimetableRequest2",
    "ProductionTimetableRequestStructure",
    "ProductionTimetableServiceCapabilities",
    "ProductionTimetableServiceCapabilitiesStructure",
    "ProductionTimetableSubscriptionRequest",
    "ProductionTimetableSubscriptionStructure",
    "ProductionTimetableTopicGroupLines",
    "ProgressBetweenStopsStructure",
    "ProgressRateEnumeration",
    "PromptType",
    "PtAdviceStructure",
    "PtConsequenceStructure",
    "PtConsequencesStructure",
    "PtSituationElement",
    "PtSituationElementStructure",
    "PublicEvent",
    "PublicEventTypeEnum",
    "PublishToAlertsAction",
    "PublishToAlertsActionStructure",
    "PublishToDisplayAction",
    "PublishToDisplayActionStructure",
    "PublishToMobileAction",
    "PublishToMobileActionStructure",
    "PublishToTvAction",
    "PublishToTvActionStructure",
    "PublishToWebAction",
    "PublishToWebActionStructure",
    "PublishedLineName",
    "PublishingActionStructure",
    "PushedActionStructure",
    "PyschosensoryNeedEnumeration",
    "QualityIndexEnumeration",
    "QuayRefStructure1",
    "QuayRefStructure2",
    "QuayType",
    "RailSubmode",
    "RailSubmodesOfTransportEnumeration",
    "ReasonContentStructure",
    "ReasonForRemoval",
    "RecommendationContentStructure",
    "RecommendedActionStructure",
    "RecordedCall",
    "RecordedCallStructure",
    "RecordedDepartureCapacities",
    "RecordedDepartureOccupancy",
    "ReferencePointDirectionEnum",
    "ReferenceSettings",
    "ReferenceType",
    "ReferencesStructure",
    "RefreshmentFacility",
    "RefreshmentFacilityEnumeration",
    "RegionRefStructure",
    "RelatedCallStructure",
    "RelatedJourney",
    "RelatedJourneyPartStructure",
    "RelatedJourneyStructure",
    "RelatedSituationStructure",
    "RelatedToEnumeration",
    "RelativeTime",
    "RelativeTrafficFlowEnum",
    "RemarkContentStructure",
    "RemedyStructure",
    "RemedyTypeEnumeration",
    "RemovedDatedVehicleJourneyStructure",
    "RemovedServiceJourneyInterchangeStructure",
    "ReportType",
    "ReportTypeEnumeration",
    "RequestStructure",
    "RequestTimestamp",
    "RequestTypeEnum",
    "RequestorRef",
    "ReroutingManagement",
    "ReroutingManagementTypeEnum",
    "ReservedSpaceFacility",
    "ReservedSpaceFacilityEnumeration",
    "ResponseEndpointStructure",
    "ResponseEnum",
    "ResponseStatus",
    "ResponseStructure",
    "ResponseTimestamp",
    "RetailFacility",
    "RetailFacilityEnumeration",
    "ReversePropertyName",
    "RoadConditions",
    "RoadFilterStructure",
    "RoadMaintenanceTypeEnum",
    "RoadOperatorServiceDisruption",
    "RoadOperatorServiceDisruptionTypeEnum",
    "RoadOrCarriagewayOrLaneManagement",
    "RoadOrCarriagewayOrLaneManagementTypeEnum",
    "RoadSituationElement",
    "RoadSituationElementStructure",
    "RoadSurfaceConditionInformation",
    "RoadSurfaceConditionMeasurements",
    "RoadsideAssistance",
    "RoadsideAssistanceTypeEnum",
    "RoadsideReferencePoint",
    "RoadsideReferencePointLinear",
    "RoadsideReferencePointPrimaryLocation",
    "RoadsideReferencePointSecondaryLocation",
    "RoadsideServiceDisruption",
    "RoadsideServiceDisruptionTypeEnum",
    "Roadworks",
    "RoadworksDurationEnum",
    "RoadworksScaleEnum",
    "RouteDirectionStructure",
    "RouteLinkRefStructure",
    "RouteName",
    "RoutePointType",
    "RoutePointTypeEnumeration",
    "RouteRefStructure",
    "SanitaryFacility",
    "SanitaryFacilityEnumeration",
    "ScopeTypeEnumeration",
    "SectionRefStructure",
    "SelfDriveSubmode",
    "SelfDriveSubmodesOfTransportEnumeration",
    "SensitivityEnumeration",
    "ServiceCapabilitiesRequestStructure",
    "ServiceConditionEnumeration",
    "ServiceDelivery",
    "ServiceDeliveryBodyStructure",
    "ServiceDeliveryErrorConditionElement",
    "ServiceDeliveryErrorConditionStructure",
    "ServiceDeliveryRequestStatusGroupErrorCondition",
    "ServiceDeliveryStructure",
    "ServiceException",
    "ServiceExceptionEnumeration",
    "ServiceExceptionStructure",
    "ServiceFeature",
    "ServiceFeatureRef",
    "ServiceFeatureRefStructure",
    "ServiceFeatureStructure",
    "ServiceFeaturesDelivery",
    "ServiceFeaturesDeliveryStructure",
    "ServiceFeaturesDiscoveryRequestStructure",
    "ServiceFeaturesRequest",
    "ServiceJourneyInterchangeStructure",
    "ServiceLinkViewStructure",
    "ServiceLinkViewsStructure",
    "ServiceNotAvailableError",
    "ServiceNotAvailableErrorStructure",
    "ServiceRequest",
    "ServiceRequestContextStructure",
    "ServiceRequestStructure",
    "Severity",
    "SeverityEnumeration",
    "SignSetting",
    "SimpleActionStructure",
    "SimpleContactStructure",
    "Siri",
    "SiriProducerRpcPortCheckStatus",
    "SiriProducerRpcPortCheckStatusInput",
    "SiriProducerRpcPortCheckStatusOutput",
    "SiriProducerRpcPortConnectionLinksDiscovery",
    "SiriProducerRpcPortConnectionLinksDiscoveryInput",
    "SiriProducerRpcPortConnectionLinksDiscoveryOutput",
    "SiriProducerRpcPortDataSupply",
    "SiriProducerRpcPortDataSupplyInput",
    "SiriProducerRpcPortDataSupplyOutput",
    "SiriProducerRpcPortDeleteSubscription",
    "SiriProducerRpcPortDeleteSubscriptionInput",
    "SiriProducerRpcPortDeleteSubscriptionOutput",
    "SiriProducerRpcPortGetCapabilities",
    "SiriProducerRpcPortGetCapabilitiesInput",
    "SiriProducerRpcPortGetCapabilitiesOutput",
    "SiriProducerRpcPortGetConnectionMonitoring",
    "SiriProducerRpcPortGetConnectionMonitoringInput",
    "SiriProducerRpcPortGetConnectionMonitoringOutput",
    "SiriProducerRpcPortGetConnectionTimetable",
    "SiriProducerRpcPortGetConnectionTimetableInput",
    "SiriProducerRpcPortGetConnectionTimetableOutput",
    "SiriProducerRpcPortGetControlAction",
    "SiriProducerRpcPortGetControlActionInput",
    "SiriProducerRpcPortGetControlActionOutput",
    "SiriProducerRpcPortGetEstimatedTimetable",
    "SiriProducerRpcPortGetEstimatedTimetableInput",
    "SiriProducerRpcPortGetEstimatedTimetableOutput",
    "SiriProducerRpcPortGetFacilityMonitoring",
    "SiriProducerRpcPortGetFacilityMonitoringInput",
    "SiriProducerRpcPortGetFacilityMonitoringOutput",
    "SiriProducerRpcPortGetGeneralMessage",
    "SiriProducerRpcPortGetGeneralMessageInput",
    "SiriProducerRpcPortGetGeneralMessageOutput",
    "SiriProducerRpcPortGetMultipleStopMonitoring",
    "SiriProducerRpcPortGetMultipleStopMonitoringInput",
    "SiriProducerRpcPortGetMultipleStopMonitoringOutput",
    "SiriProducerRpcPortGetProductionTimetable",
    "SiriProducerRpcPortGetProductionTimetableInput",
    "SiriProducerRpcPortGetProductionTimetableOutput",
    "SiriProducerRpcPortGetSiriService",
    "SiriProducerRpcPortGetSiriServiceInput",
    "SiriProducerRpcPortGetSiriServiceOutput",
    "SiriProducerRpcPortGetSituationExchange",
    "SiriProducerRpcPortGetSituationExchangeInput",
    "SiriProducerRpcPortGetSituationExchangeOutput",
    "SiriProducerRpcPortGetStopMonitoring",
    "SiriProducerRpcPortGetStopMonitoringInput",
    "SiriProducerRpcPortGetStopMonitoringOutput",
    "SiriProducerRpcPortGetStopTimetable",
    "SiriProducerRpcPortGetStopTimetableInput",
    "SiriProducerRpcPortGetStopTimetableOutput",
    "SiriProducerRpcPortGetVehicleMonitoring",
    "SiriProducerRpcPortGetVehicleMonitoringInput",
    "SiriProducerRpcPortGetVehicleMonitoringOutput",
    "SiriProducerRpcPortLinesDiscovery",
    "SiriProducerRpcPortLinesDiscoveryInput",
    "SiriProducerRpcPortLinesDiscoveryOutput",
    "SiriProducerRpcPortStopPointsDiscovery",
    "SiriProducerRpcPortStopPointsDiscoveryInput",
    "SiriProducerRpcPortStopPointsDiscoveryOutput",
    "SiriProducerRpcPortSubscribe",
    "SiriProducerRpcPortSubscribeInput",
    "SiriProducerRpcPortSubscribeOutput",
    "SiriServiceAnswer",
    "SiriServiceDeliveryStructure",
    "SiriServiceRequest",
    "SiriSubscriptionRequestStructure",
    "SiteMeasurements",
    "SiteRef",
    "SiteRefStructure",
    "Situation",
    "SituationElementStructure",
    "SituationExchangeAnswer",
    "SituationExchangeCapabilitiesRequest",
    "SituationExchangeCapabilitiesResponse",
    "SituationExchangeCapabilitiesResponseStructure",
    "SituationExchangeDeliveriesStructure",
    "SituationExchangeDelivery",
    "SituationExchangeDeliveryStructure",
    "SituationExchangePayloadGroupSituations",
    "SituationExchangePermissions",
    "SituationExchangeRequest1",
    "SituationExchangeRequest2",
    "SituationExchangeRequestStructure",
    "SituationExchangeServiceCapabilities",
    "SituationExchangeServiceCapabilitiesStructure",
    "SituationExchangeServicePermissionStructure",
    "SituationExchangeSubscriptionRequest",
    "SituationExchangeSubscriptionStructure",
    "SituationExchangeTopicGroupSituationRoadFilter",
    "SituationFullRef",
    "SituationFullRefStructure",
    "SituationNetworkFilterGroupLines",
    "SituationNumber",
    "SituationPublication",
    "SituationRecord",
    "SituationRef",
    "SituationRefStructure",
    "SituationSharedRefStructure",
    "SituationSimpleRef",
    "SituationSimpleRefStructure",
    "SituationSourceStructure",
    "SituationSourceTypeEnumeration",
    "SituationVersion",
    "Source",
    "SourceTypeEnum",
    "SpeedManagement",
    "SpeedManagementTypeEnum",
    "SpeedPercentile",
    "SrsName",
    "Status",
    "StatusEnumeration",
    "StatusResponseStructure",
    "StepFreeAccess",
    "StopAreaRefStructure",
    "StopAssignmentStructure",
    "StopLineNotice",
    "StopLineNoticeCancellation",
    "StopLineNoticeCancellationStructure",
    "StopLineNoticeStructure",
    "StopMonitorPermissionStructure",
    "StopMonitoringAnswer",
    "StopMonitoringCapabilitiesRequest",
    "StopMonitoringCapabilitiesResponse",
    "StopMonitoringCapabilitiesResponseStructure",
    "StopMonitoringCapabilityRequestPolicyStructure",
    "StopMonitoringDeliveriesStructure",
    "StopMonitoringDelivery",
    "StopMonitoringDeliveryStructure",
    "StopMonitoringDetailEnumeration",
    "StopMonitoringFilterStructure",
    "StopMonitoringMultipleRequest1",
    "StopMonitoringMultipleRequest2",
    "StopMonitoringMultipleRequestStructure",
    "StopMonitoringPermissions",
    "StopMonitoringRequest1",
    "StopMonitoringRequest2",
    "StopMonitoringRequestPolicyGroupMaximumNumberOfCalls",
    "StopMonitoringRequestStructure",
    "StopMonitoringServiceCapabilities",
    "StopMonitoringServiceCapabilitiesStructure",
    "StopMonitoringServicePermissionStructure",
    "StopMonitoringSubscriptionRequest",
    "StopMonitoringSubscriptionStructure",
    "StopNotice",
    "StopNoticeCancellation",
    "StopNoticeCancellationStructure",
    "StopNoticeStructure",
    "StopPathLinkRefStructure",
    "StopPlaceComponentRefStructure",
    "StopPlaceComponentTypeEnumeration",
    "StopPlaceEntranceRefStructure",
    "StopPlaceRef",
    "StopPlaceRefStructure",
    "StopPlaceRefsStructure",
    "StopPlaceSpaceRefStructure",
    "StopPlaceStatusEnumeration",
    "StopPlaceTypeEnumeration",
    "StopPointAllocation",
    "StopPointInPatternStructure",
    "StopPointName",
    "StopPointRef",
    "StopPointRefStructure",
    "StopPointStatusTimeScope",
    "StopPointType",
    "StopPointTypeEnumeration",
    "StopPointsDelivery",
    "StopPointsDeliveryStructure",
    "StopPointsDetailEnumeration",
    "StopPointsDiscoveryAnswer",
    "StopPointsDiscoveryRequest",
    "StopPointsDiscoveryRequestStructure",
    "StopPointsRequest",
    "StopRefs",
    "StopTimetableAnswer",
    "StopTimetableCapabilitiesRequest",
    "StopTimetableCapabilitiesResponse",
    "StopTimetableCapabilitiesResponseStructure",
    "StopTimetableCapabilityRequestPolicyStructure",
    "StopTimetableDeliveriesStructure",
    "StopTimetableDelivery",
    "StopTimetableDeliveryStructure",
    "StopTimetablePermissions",
    "StopTimetableRequest1",
    "StopTimetableRequest2",
    "StopTimetableRequestStructure",
    "StopTimetableServiceCapabilities",
    "StopTimetableServiceCapabilitiesStructure",
    "StopTimetableServicePermissionStructure",
    "StopTimetableSubscriptionRequest",
    "StopTimetableSubscriptionStructure",
    "StopVisitTypeEnumeration",
    "StoppingPositionChangedDepartureStructure",
    "SubjectTypeOfWorksEnum",
    "Subjects",
    "Subscription",
    "SubscriptionAnswer",
    "SubscriptionContextStructure",
    "SubscriptionFilterRefStructure",
    "SubscriptionFilterStructure",
    "SubscriptionQualifierStructure",
    "SubscriptionRefStructure",
    "SubscriptionRequest1",
    "SubscriptionRequest2",
    "SubscriptionRequestStructure",
    "SubscriptionResponse",
    "SubscriptionResponseBodyStructure",
    "SubscriptionResponseStructure",
    "SubscriptionStateEnum",
    "SubscriptionTerminatedNotification",
    "SubscriptionTerminatedNotificationStructure",
    "SuitabilityEnumeration",
    "SuitabilityStructure",
    "SummaryContentStructure",
    "SupplementaryPositionalDescription",
    "SurfaceArrayPropertyType",
    "SurfaceProperty",
    "SurfacePropertyType",
    "Target",
    "TargetElement",
    "TargetPoint",
    "TargetedCall",
    "TargetedCallStructure",
    "TargetedInterchangeStructure",
    "TargetedVehicleJourney",
    "TargetedVehicleJourneyStructure",
    "TaxiSubmode",
    "TaxiSubmodesOfTransportEnumeration",
    "TelecabinSubmode",
    "TelecabinSubmodesOfTransportEnumeration",
    "Temperature",
    "TemperatureInformation",
    "TemporalGroupRepetitions",
    "TerminateSubscriptionRequest",
    "TerminateSubscriptionRequestBodyStructure",
    "TerminateSubscriptionRequestStructure",
    "TerminateSubscriptionResponse",
    "TerminateSubscriptionResponseStructure",
    "TerminationResponseStatusStructure",
    "TextualContentStructure",
    "TicketRestrictionEnumeration",
    "TicketRestrictionType",
    "TicketingFacility",
    "TicketingFacilityEnumeration",
    "TimePeriodByHour",
    "TimePeriodOfDay",
    "TimebandStructure",
    "TimedCalls",
    "TimetableType",
    "TimetableTypeEnumeration",
    "TimetableValidityPeriod",
    "TimetabledFeederArrival",
    "TimetabledFeederArrivalCancellation",
    "TimetabledFeederArrivalCancellationStructure",
    "TimetabledFeederArrivalStructure",
    "TimetabledStopVisitCancellationStructure",
    "TimetabledStopVisitStructure",
    "TimingPoint",
    "ToServiceJourneyInterchangeStructure",
    "TpegAreaDescriptor",
    "TpegAreaLocation",
    "TpegDescriptor",
    "TpegFramedPoint",
    "TpegGeometricArea",
    "TpegHeight",
    "TpegIlcPointDescriptor",
    "TpegJunction",
    "TpegJunctionPointDescriptor",
    "TpegLinearLocation",
    "TpegLoc01AreaLocationSubtypeEnum",
    "TpegLoc01FramedPointLocationSubtypeEnum",
    "TpegLoc01LinearLocationSubtypeEnum",
    "TpegLoc01SimplePointLocationSubtypeEnum",
    "TpegLoc02DirectionTypeEnum",
    "TpegLoc03AreaDescriptorSubtypeEnum",
    "TpegLoc03IlcPointDescriptorSubtypeEnum",
    "TpegLoc03JunctionPointDescriptorSubtypeEnum",
    "TpegLoc03OtherPointDescriptorSubtypeEnum",
    "TpegLoc04HeightTypeEnum",
    "TpegNamedOnlyArea",
    "TpegNonJunctionPoint",
    "TpegOtherPointDescriptor",
    "TpegPoint",
    "TpegPointDescriptor",
    "TpegPointLocation",
    "TpegSimplePoint",
    "TrafficConcentration",
    "TrafficConstrictionTypeEnum",
    "TrafficElement",
    "TrafficFlow",
    "TrafficFlowCharacteristicsEnum",
    "TrafficHeadway",
    "TrafficSpeed",
    "TrafficStatusEnum",
    "TrafficStatusValue",
    "TrafficTrendTypeEnum",
    "TrafficTypeEnum",
    "TrafficValue",
    "TrafficView",
    "TrafficViewPublication",
    "TrafficViewRecord",
    "Train",
    "TrainBlockPartStructure",
    "TrainComponent",
    "TrainComponentRef",
    "TrainComponentRefStructure",
    "TrainComponentStructure",
    "TrainElement",
    "TrainElementRef",
    "TrainElementRefStructure",
    "TrainElementStructure",
    "TrainElementTypeEnumeration",
    "TrainGroupTrainComponents",
    "TrainInCompoundTrain",
    "TrainInCompoundTrainGroupPassages",
    "TrainInCompoundTrainRef",
    "TrainInCompoundTrainRefStructure",
    "TrainInCompoundTrainStructure",
    "TrainNumberRefStructure",
    "TrainOperationalInfoGroupJourneyParts",
    "TrainOperationalInfoGroupTrainNumbers",
    "TrainPartRefStructure",
    "TrainRef",
    "TrainRefStructure",
    "TrainSizeEnumeration",
    "TrainStructure",
    "TramSubmode",
    "TramSubmodesOfTransportEnumeration",
    "TransitInformation",
    "TransitServiceInformationEnum",
    "TransitServiceTypeEnum",
    "TransportDescriptionStructure",
    "TravelTimeTrendTypeEnum",
    "TravelTimeTypeEnum",
    "TravelTimeValue",
    "TypeOfActivatedJourneyEnumeration",
    "TypeOfFuelEnumeration",
    "TypeOfNestedQuayEnumeration",
    "TypeOfValue",
    "TypeOfValueRefStructure",
    "TypeOfValueStructure",
    "TypeOfVehicleFuelStructure",
    "TypesOfValue",
    "TypesOfValueStructure",
    "UnapprovedKeyAccessError",
    "UnapprovedKeyAccessStructure",
    "UndefinedReason",
    "UnknownEndpointError",
    "UnknownEndpointErrorStructure",
    "UnknownExtensionsError",
    "UnknownExtensionsErrorStructure",
    "UnknownParticipantError",
    "UnknownParticipantErrorStructure",
    "UnknownReason",
    "UnknownSubscriberError",
    "UnknownSubscriberErrorStructure",
    "UnknownSubscriptionError",
    "UnknownSubscriptionErrorStructure",
    "UpdateMethodEnum",
    "UrgencyEnum",
    "UrlLink",
    "UrlLinkTypeEnum",
    "UserNeedStructure",
    "Validity",
    "ValidityConditionStructure",
    "ValidityConditionsStructure",
    "ValidityStatusEnum",
    "ValueSet",
    "ValueSetStructure",
    "ValuesStructure",
    "VariableMessageSignSetting",
    "Vector",
    "VectorType",
    "Vehicle",
    "VehicleActivityCancellationStructure",
    "VehicleActivityStructure",
    "VehicleAtStop",
    "VehicleCharacteristics",
    "VehicleDetectingStructure",
    "VehicleDetectionTime",
    "VehicleEquipmentEnum",
    "VehicleFeature",
    "VehicleFeatureRefStructure",
    "VehicleFeaturesDelivery",
    "VehicleFeaturesDeliveryStructure",
    "VehicleFeaturesRequest",
    "VehicleFeaturesRequestStructure",
    "VehicleFeaturesStructure",
    "VehicleHeadway",
    "VehicleInFormationStatusEnumeration",
    "VehicleInFormationStatusStructure",
    "VehicleJourneyRef",
    "VehicleJourneyRefStructure",
    "VehicleMode",
    "VehicleModesOfTransportEnumeration",
    "VehicleMonitorPermissionStructure",
    "VehicleMonitoringAnswer",
    "VehicleMonitoringCapabilitiesRequest",
    "VehicleMonitoringCapabilitiesResponse",
    "VehicleMonitoringCapabilitiesResponseStructure",
    "VehicleMonitoringCapabilityRequestPolicyStructure",
    "VehicleMonitoringDeliveriesStructure",
    "VehicleMonitoringDelivery",
    "VehicleMonitoringDeliveryStructure",
    "VehicleMonitoringDetailEnumeration",
    "VehicleMonitoringPermissions",
    "VehicleMonitoringRefStructure",
    "VehicleMonitoringRequest1",
    "VehicleMonitoringRequest2",
    "VehicleMonitoringRequestPolicyGroupMaximumNumberOfCalls",
    "VehicleMonitoringRequestStructure",
    "VehicleMonitoringServiceCapabilities",
    "VehicleMonitoringServiceCapabilitiesStructure",
    "VehicleMonitoringServicePermissionStructure",
    "VehicleMonitoringSubscriptionRequest",
    "VehicleMonitoringSubscriptionStructure",
    "VehicleObstruction",
    "VehicleObstructionTypeEnum",
    "VehicleOccupancyStructure",
    "VehicleOrientationRelativeToQuay",
    "VehicleRef",
    "VehicleRefStructure",
    "VehicleSpeed",
    "VehicleStatusEnum",
    "VehicleStatusEnumeration",
    "VehicleStoppingPlaceRefStructure",
    "VehicleStoppingPositionRefStructure",
    "VehicleTypeEnum",
    "VehicleTypeGroupFacilities",
    "VehicleTypePropertiesGroupMaximumPassengerCapacities",
    "VehicleUsageEnum",
    "VehicleWorkAssignment",
    "VerificationStatus",
    "VerificationStatusEnumeration",
    "VersionRef",
    "VersionRefStructure",
    "VersionedObjectStructure",
    "ViaName",
    "ViaNameStructure",
    "ViaRef",
    "Visibility",
    "VisibilityInformation",
    "VisitNumber",
    "VisualSignsAvailable",
    "VmsFaultEnum",
    "VmsTypeEnum",
    "WaitProlongedDepartureStructure",
    "WaterSubmode",
    "WaterSubmodesOfTransportEnumeration",
    "WeatherRelatedRoadConditionTypeEnum",
    "WeatherRelatedRoadConditions",
    "WeatherValue",
    "WeekOfMonthEnum",
    "WheelchairAccess",
    "WidthCharacteristic",
    "WillWaitStructure",
    "Wind",
    "WindInformation",
    "WinterDrivingManagement",
    "WinterEquipmentManagementTypeEnum",
    "WorkflowStatusEnumeration",
    "WsServiceRequestInfoStructure",
    "WsSubscriptionRequestInfoStructure",
    "ZoneProjection",
    "ZoneProjectionStructure",
    "ZoneRefStructure",
]
