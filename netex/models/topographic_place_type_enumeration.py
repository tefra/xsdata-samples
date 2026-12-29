from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class TopographicPlaceTypeEnumeration(StrEnum):
    """
    Allowed values for classifying TOPOGRAPHIC PLACEs.

    Attributes:
        CONTINENT: +v1.1
        INTERREGION: +v1.1
        COUNTRY: +v1.1
        PRINCIPALITY:
        STATE:
        PROVINCE: Country, province, principality - e.g. E.g. England,
            Wales.
        REGION:
        COUNTY:
        AREA:
        CONURBATION:
        CITY: Locality is a city.
        MUNICIPALITY: +v1.1
        QUARTER:
        SUBURB: Locality is an urban sub-area.
        TOWN: Locality is a town.
        URBAN_CENTRE: Locality is a City Centre or Town Centre ZONE of
            another town or city locality.
        DISTRICT:
        PARISH:
        VILLAGE: Locality is a village.
        HAMLET: Locality is a hamlet.
        PLACE_OF_INTEREST: Locality is a place of interest whose name is
            distinct from another locality.
        OTHER: Locality is none of the other types.
        UNRECORDED: Locality type is not yet specified.
    """

    CONTINENT = "continent"
    INTERREGION = "interregion"
    COUNTRY = "country"
    PRINCIPALITY = "principality"
    STATE = "state"
    PROVINCE = "province"
    REGION = "region"
    COUNTY = "county"
    AREA = "area"
    CONURBATION = "conurbation"
    CITY = "city"
    MUNICIPALITY = "municipality"
    QUARTER = "quarter"
    SUBURB = "suburb"
    TOWN = "town"
    URBAN_CENTRE = "urbanCentre"
    DISTRICT = "district"
    PARISH = "parish"
    VILLAGE = "village"
    HAMLET = "hamlet"
    PLACE_OF_INTEREST = "placeOfInterest"
    OTHER = "other"
    UNRECORDED = "unrecorded"
