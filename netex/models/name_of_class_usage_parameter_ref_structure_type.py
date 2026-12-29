from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassUsageParameterRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    UsageParameter.
    """

    ADDITIONAL_DRIVER_OPTION = "AdditionalDriverOption"
    CANCELLING = "Cancelling"
    CHARGING_POLICY = "ChargingPolicy"
    COMMERCIAL_PROFILE = "CommercialProfile"
    COMPANION_PROFILE = "CompanionProfile"
    ELIGIBILITY_CHANGE_POLICY = "EligibilityChangePolicy"
    ENTITLEMENT_GIVEN = "EntitlementGiven"
    ENTITLEMENT_REQUIRED = "EntitlementRequired"
    EXCHANGING = "Exchanging"
    FREQUENCY_OF_USE = "FrequencyOfUse"
    GROUP_TICKET = "GroupTicket"
    INTERCHANGING = "Interchanging"
    LUGGAGE_ALLOWANCE = "LuggageAllowance"
    MINIMUM_STAY = "MinimumStay"
    PENALTY_POLICY = "PenaltyPolicy"
    PURCHASE_WINDOW = "PurchaseWindow"
    REFUNDING = "Refunding"
    RENTAL_OPTION = "RentalOption"
    RENTAL_PENALTY_POLICY = "RentalPenaltyPolicy"
    REPLACING = "Replacing"
    RESELLING = "Reselling"
    RESERVING = "Reserving"
    ROUND_TRIP = "RoundTrip"
    ROUTING = "Routing"
    SALES_OFFER_PACKAGE_ENTITLEMENT_GIVEN = "SalesOfferPackageEntitlementGiven"
    SALES_OFFER_PACKAGE_ENTITLEMENT_REQUIRED = (
        "SalesOfferPackageEntitlementRequired"
    )
    STEP_LIMIT = "StepLimit"
    SUBSCRIBING = "Subscribing"
    SUSPENDING = "Suspending"
    TRANSFERABILITY = "Transferability"
    USAGE_VALIDITY_PERIOD = "UsageValidityPeriod"
    USER_PROFILE = "UserProfile"
    VEHICLE_POOLER_PROFILE = "VehiclePoolerProfile"
