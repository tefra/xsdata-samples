from __future__ import annotations

from dataclasses import dataclass, field

from .fare_structure_type_enumeration import FareStructureTypeEnumeration
from .operator_restrictions_enumeration import OperatorRestrictionsEnumeration
from .tariff_basis_enumeration import TariffBasisEnumeration
from .train_restrictions_enumeration import TrainRestrictionsEnumeration
from .vehicle_collection_enumeration import VehicleCollectionEnumeration

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ConditionSummaryStructure:
    """
    Type for condition summary.

    Attributes:
        fare_structure_type: TypeOfFareCondition.
        tariff_basis: Basis used to compute fares.
        has_notices: Whether the product has NOTICEs associated with it.
        provides_card: Whether the product provides a card with it.
        goes_on_card: Whether the product requires a card to fulfil it.
        is_personal: Whether the product is personalised or anonymous.
        requires_photo: Whether the product requires a photo.
        must_carry: Whether the product requires the card to be carried
            by the user.
        requires_account: Whether the product requires the user to
            register for an account for billing. +v1.1
        is_supplement: Whether the product is a supplement to another
            product.
        requires_entitlement: Whether the product requires ENTITLEMENT
            REQUIRED other products.
        gives_entitlement: Whether the product grants ENTITLEMENT
            REQUIRED other products.
        has_operator_restrictions: Restrictions on which OPERATOR's
            services can be used.
        has_travel_time_restrictions: Whether there are restrictions on
            travel durations.
        has_route_restrictions: Whether there are restrictions on which
            routes can be used.
        train_restrictions: Restrictions on which trains can be used.
        has_zone_restrictions: Whether there are restrictions on which
            zones can be used.
        can_break_journey: Whether the journey can be interrupted by a
            stay at an intermediate station.
        return_trips_only: Whether the return trip must also be
            purchased.
        night_train: Whether the trip uses a night Train.
        can_change_class: Whether the class of usage can subsequently be
            changed on a ticket.
        is_refundable: Whether the ticket can be refunded.
        is_exchangable: Whether the ticket can be exchanged.
        has_exchange_fee: Whether there is a charge for exchanges.
        has_discounted_fares: Whether there are any types of discounted
            fare for the FARE PRODUCT.
        allow_additional_discounts: Whether the product allows discounts
            to be compounded.
        allow_companion_discounts: Whether the product allows a
            companion discount for eligible users.
        has_minimum_price: Whether a minimum price applies to FARE
            PRODUCT.
        requires_positive_balance: Whether if combined with other
            products on the same smart card, requires an overall balance
            for any product to work. Eg a Travel Pass may be disabled if
            the Pay as you go for other areas in in arrears.
        requires_deposit: Requires a deposit. +v1.2.2
        no_cash_payment: Cash payment not accepted. +v1.2.2
        has_purchase_conditions: Whether the product has purchase
            conditions.
        has_dynamic_pricing: Whether there is dynamic i.e. yield managed
            pricing for the product.
        requires_reservation: Whether the product requires a
            reservation.
        has_reservation_fee: Whether there is a charge for reservations.
        has_quota: Whether the product has quotas.
        penalty_if_without_ticket: Whether there is a penalty for
            travelling without a ticket, i.e. tickets can not be bought
            on-board. +v1.1
        available_on_subscription: Whether the product is available on
            subscription. +v1.1
        unlimited_mileage: Whether mileage is unlimited. +v1.2.2
        like_for_like_refuelling: Refuelling policy. +v1.2.2
        vehicle_collection: Vehicle collection process. +v1.2.2
    """

    fare_structure_type: FareStructureTypeEnumeration | None = field(
        default=None,
        metadata={
            "name": "FareStructureType",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    tariff_basis: TariffBasisEnumeration | None = field(
        default=None,
        metadata={
            "name": "TariffBasis",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    has_notices: bool | None = field(
        default=None,
        metadata={
            "name": "HasNotices",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "false",
        },
    )
    provides_card: bool | None = field(
        default=None,
        metadata={
            "name": "ProvidesCard",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "false",
        },
    )
    goes_on_card: bool | None = field(
        default=None,
        metadata={
            "name": "GoesOnCard",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "false",
        },
    )
    is_personal: bool | None = field(
        default=None,
        metadata={
            "name": "IsPersonal",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "false",
        },
    )
    requires_photo: bool | None = field(
        default=None,
        metadata={
            "name": "RequiresPhoto",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "false",
        },
    )
    must_carry: bool | None = field(
        default=None,
        metadata={
            "name": "MustCarry",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "false",
        },
    )
    requires_account: bool | None = field(
        default=None,
        metadata={
            "name": "RequiresAccount",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "false",
        },
    )
    is_supplement: bool | None = field(
        default=None,
        metadata={
            "name": "IsSupplement",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "false",
        },
    )
    requires_entitlement: bool | None = field(
        default=None,
        metadata={
            "name": "RequiresEntitlement",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "false",
        },
    )
    gives_entitlement: bool | None = field(
        default=None,
        metadata={
            "name": "GivesEntitlement",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "false",
        },
    )
    has_operator_restrictions: OperatorRestrictionsEnumeration | None = field(
        default=None,
        metadata={
            "name": "HasOperatorRestrictions",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "anyTrain",
        },
    )
    has_travel_time_restrictions: bool | None = field(
        default=None,
        metadata={
            "name": "HasTravelTimeRestrictions",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "false",
        },
    )
    has_route_restrictions: bool | None = field(
        default=None,
        metadata={
            "name": "HasRouteRestrictions",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "false",
        },
    )
    train_restrictions: TrainRestrictionsEnumeration | None = field(
        default=None,
        metadata={
            "name": "TrainRestrictions",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "anyTrain",
        },
    )
    has_zone_restrictions: bool | None = field(
        default=None,
        metadata={
            "name": "HasZoneRestrictions",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "false",
        },
    )
    can_break_journey: bool | None = field(
        default=None,
        metadata={
            "name": "CanBreakJourney",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "false",
        },
    )
    return_trips_only: bool | None = field(
        default=None,
        metadata={
            "name": "ReturnTripsOnly",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "false",
        },
    )
    night_train: bool | None = field(
        default=None,
        metadata={
            "name": "NightTrain",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "false",
        },
    )
    can_change_class: bool | None = field(
        default=None,
        metadata={
            "name": "CanChangeClass",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "false",
        },
    )
    is_refundable: bool | None = field(
        default=None,
        metadata={
            "name": "IsRefundable",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "true",
        },
    )
    is_exchangable: bool | None = field(
        default=None,
        metadata={
            "name": "IsExchangable",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "true",
        },
    )
    has_exchange_fee: bool | None = field(
        default=None,
        metadata={
            "name": "HasExchangeFee",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "false",
        },
    )
    has_discounted_fares: bool | None = field(
        default=None,
        metadata={
            "name": "HasDiscountedFares",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "false",
        },
    )
    allow_additional_discounts: bool | None = field(
        default=None,
        metadata={
            "name": "AllowAdditionalDiscounts",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "false",
        },
    )
    allow_companion_discounts: bool | None = field(
        default=None,
        metadata={
            "name": "AllowCompanionDiscounts",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "false",
        },
    )
    has_minimum_price: bool | None = field(
        default=None,
        metadata={
            "name": "HasMinimumPrice",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "false",
        },
    )
    requires_positive_balance: bool | None = field(
        default=None,
        metadata={
            "name": "RequiresPositiveBalance",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "true",
        },
    )
    requires_deposit: bool | None = field(
        default=None,
        metadata={
            "name": "RequiresDeposit",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "true",
        },
    )
    no_cash_payment: bool | None = field(
        default=None,
        metadata={
            "name": "NoCashPayment",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "true",
        },
    )
    has_purchase_conditions: bool | None = field(
        default=None,
        metadata={
            "name": "HasPurchaseConditions",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "false",
        },
    )
    has_dynamic_pricing: bool | None = field(
        default=None,
        metadata={
            "name": "HasDynamicPricing",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "false",
        },
    )
    requires_reservation: bool | None = field(
        default=None,
        metadata={
            "name": "RequiresReservation",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "false",
        },
    )
    has_reservation_fee: bool | None = field(
        default=None,
        metadata={
            "name": "HasReservationFee",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "false",
        },
    )
    has_quota: bool | None = field(
        default=None,
        metadata={
            "name": "HasQuota",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "false",
        },
    )
    penalty_if_without_ticket: bool | None = field(
        default=None,
        metadata={
            "name": "PenaltyIfWithoutTicket",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "false",
        },
    )
    available_on_subscription: bool | None = field(
        default=None,
        metadata={
            "name": "AvailableOnSubscription",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "false",
        },
    )
    unlimited_mileage: bool | None = field(
        default=None,
        metadata={
            "name": "UnlimitedMileage",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "true",
        },
    )
    like_for_like_refuelling: bool | None = field(
        default=None,
        metadata={
            "name": "LikeForLikeRefuelling",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "true",
        },
    )
    vehicle_collection: VehicleCollectionEnumeration | None = field(
        default=None,
        metadata={
            "name": "VehicleCollection",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
