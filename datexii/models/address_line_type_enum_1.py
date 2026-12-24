from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/locationExtension"


class AddressLineTypeEnum1(StrEnum):
    APARTMENT = "apartment"
    BUILDING = "building"
    PO_BOX = "poBox"
    UNIT = "unit"
    REGION = "region"
    TOWN = "town"
    DISTRICT_TERRITORY = "districtTerritory"
    FLOOR = "floor"
    STREET = "street"
    HOUSE_NUMBER = "houseNumber"
    GENERAL_TEXT_LINE = "generalTextLine"
    EXTENDED = "_extended"
