from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassAssignmentRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    Assignment.
    """

    ACCESS_RIGHT_PARAMETER_ASSIGNMENT = "AccessRightParameterAssignment"
    ACTIVATION_ASSIGNMENT = "ActivationAssignment"
    CHECK_CONSTRAINT = "CheckConstraint"
    CHECK_CONSTRAINT_DELAY = "CheckConstraintDelay"
    CHECK_CONSTRAINT_THROUGHPUT = "CheckConstraintThroughput"
    CUSTOMER_PURCHASE_PARAMETER_ASSIGNMENT = (
        "CustomerPurchaseParameterAssignment"
    )
    DAY_TYPE_ASSIGNMENT = "DayTypeAssignment"
    DECK_ENTRANCE_ASSIGNMENT = "DeckEntranceAssignment"
    DECK_PLAN_ASSIGNMENT = "DeckPlanAssignment"
    DISPLAY_ASSIGNMENT = "DisplayAssignment"
    DISTRIBUTION_ASSIGNMENT = "DistributionAssignment"
    DYNAMIC_STOP_ASSIGNMENT = "DynamicStopAssignment"
    DYNAMIC_VEHICLE_MEETING_POINT_ASSIGNMENT = (
        "DynamicVehicleMeetingPointAssignment"
    )
    FLEXIBLE_STOP_ASSIGNMENT = "FlexibleStopAssignment"
    GENERIC_PARAMETER_ASSIGNMENT = "GenericParameterAssignment"
    GENERIC_PARAMETER_ASSIGNMENT_IN_CONTEXT = (
        "GenericParameterAssignmentInContext"
    )
    JOURNEY_ACCOUNTING = "JourneyAccounting"
    MEETING_RESTRICTION = "MeetingRestriction"
    NAVIGATION_PATH_ASSIGNMENT = "NavigationPathAssignment"
    NOTICE_ASSIGNMENT = "NoticeAssignment"
    OVERTAKING_POSSIBILITY = "OvertakingPossibility"
    PASSENGER_BOARDING_POSITION_ASSIGNMENT = (
        "PassengerBoardingPositionAssignment"
    )
    PASSENGER_STOP_ASSIGNMENT = "PassengerStopAssignment"
    RECHARGING_POINT_ASSIGNMENT = "RechargingPointAssignment"
    RESTRICTED_MANOEUVRE = "RestrictedManoeuvre"
    SALES_NOTICE_ASSIGNMENT = "SalesNoticeAssignment"
    SALES_OFFER_PACKAGE_SUBSTITUTION = "SalesOfferPackageSubstitution"
    SERVICE_EXCLUSION = "ServiceExclusion"
    SPECIFIC_PARAMETER_ASSIGNMENT = "SpecificParameterAssignment"
    TAXI_SERVICE_PLACE_ASSIGNMENT = "TaxiServicePlaceAssignment"
    TIME_DEMAND_TYPE_ASSIGNMENT = "TimeDemandTypeAssignment"
    TRAIN_COMPONENT_LABEL_ASSIGNMENT = "TrainComponentLabelAssignment"
    TRAIN_COMPONENT_STOP_ASSIGNMENT = "TrainComponentStopAssignment"
    TRAIN_STOP_ASSIGNMENT = "TrainStopAssignment"
    TRANSFER_RESTRICTION = "TransferRestriction"
    VALIDITY_PARAMETER_ASSIGNMENT = "ValidityParameterAssignment"
    VEHICLE_ACCESS_CREDENTIALS_ASSIGNMENT = (
        "VehicleAccessCredentialsAssignment"
    )
    VEHICLE_JOURNEY_STOP_ASSIGNMENT = "VehicleJourneyStopAssignment"
    VEHICLE_MEETING_POINT_ASSIGNMENT = "VehicleMeetingPointAssignment"
    VEHICLE_POOLING_PLACE_ASSIGNMENT = "VehiclePoolingPlaceAssignment"
    VEHICLE_SERVICE_PLACE_ASSIGNMENT = "VehicleServicePlaceAssignment"
    VEHICLE_SHARING_PLACE_ASSIGNMENT = "VehicleSharingPlaceAssignment"
    VEHICLE_TYPE_AT_POINT = "VehicleTypeAtPoint"
    VEHICLE_TYPE_STOP_ASSIGNMENT = "VehicleTypeStopAssignment"
