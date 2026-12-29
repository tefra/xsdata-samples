from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassFarePriceRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    FarePrice.
    """

    CAPPING_RULE_PRICE = "CappingRulePrice"
    CONTROLLABLE_ELEMENT_PRICE = "ControllableElementPrice"
    CUSTOMER_PURCHASE_PACKAGE_PRICE = "CustomerPurchasePackagePrice"
    DISTANCE_MATRIX_ELEMENT_PRICE = "DistanceMatrixElementPrice"
    FARE_PRODUCT_PRICE = "FareProductPrice"
    FARE_STRUCTURE_ELEMENT_PRICE = "FareStructureElementPrice"
    FULFILMENT_METHOD_PRICE = "FulfilmentMethodPrice"
    GEOGRAPHICAL_INTERVAL_PRICE = "GeographicalIntervalPrice"
    GEOGRAPHICAL_UNIT_PRICE = "GeographicalUnitPrice"
    PARKING_PRICE = "ParkingPrice"
    QUALITY_STRUCTURE_FACTOR_PRICE = "QualityStructureFactorPrice"
    SALES_OFFER_PACKAGE_PRICE = "SalesOfferPackagePrice"
    SERIES_CONSTRAINT_PRICE = "SeriesConstraintPrice"
    TIME_INTERVAL_PRICE = "TimeIntervalPrice"
    TIME_UNIT_PRICE = "TimeUnitPrice"
    USAGE_PARAMETER_PRICE = "UsageParameterPrice"
    VALIDABLE_ELEMENT_PRICE = "ValidableElementPrice"
