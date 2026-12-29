from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class CateringFacilityEnumeration(StrEnum):
    """
    Allowed values for Catering Facility: TPEG pti_table 23.

    Attributes:
        BAR: pti23_18
        BISTRO: pti23_26
        BUFFET:
        NO_FOOD_AVAILABLE: pti23_19
        NO_BEVERAGES_AVAILABLE: pti23_20
        RESTAURANT: pti23_1
        FIRST_CLASS_RESTAURANT:
        TROLLEY: pti23_23
        COFFEE_SHOP:
        HOT_FOOD_SERVICE:
        SELF_SERVICE:
        SNACKS: pti23_2
        FOOD_VENDING_MACHINE:
        BEVERAGE_VENDING_MACHINE:
        MINI_BAR: pti23_18_1
        BREAKFAST_IN_CAR:
        MEAL_AT_SEAT:
        OTHER:
        UNKNOWN:
    """

    BAR = "bar"
    BISTRO = "bistro"
    BUFFET = "buffet"
    NO_FOOD_AVAILABLE = "noFoodAvailable"
    NO_BEVERAGES_AVAILABLE = "noBeveragesAvailable"
    RESTAURANT = "restaurant"
    FIRST_CLASS_RESTAURANT = "firstClassRestaurant"
    TROLLEY = "trolley"
    COFFEE_SHOP = "coffeeShop"
    HOT_FOOD_SERVICE = "hotFoodService"
    SELF_SERVICE = "selfService"
    SNACKS = "snacks"
    FOOD_VENDING_MACHINE = "foodVendingMachine"
    BEVERAGE_VENDING_MACHINE = "beverageVendingMachine"
    MINI_BAR = "miniBar"
    BREAKFAST_IN_CAR = "breakfastInCar"
    MEAL_AT_SEAT = "mealAtSeat"
    OTHER = "other"
    UNKNOWN = "unknown"
