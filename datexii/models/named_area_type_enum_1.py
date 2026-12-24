from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/locationReferencing"


class NamedAreaTypeEnum1(StrEnum):
    APPLICATION_REGION = "applicationRegion"
    CONTINENT = "continent"
    COUNTRY = "country"
    COUNTRY_GROUP = "countryGroup"
    CAR_PARK_AREA = "carParkArea"
    CARPOOL_AREA = "carpoolArea"
    FUZZY_AREA = "fuzzyArea"
    INDUSTRIAL_AREA = "industrialArea"
    LAKE = "lake"
    METEOROLOGICAL_AREA = "meteorologicalArea"
    METROPOLITAN_AREA = "metropolitanArea"
    MUNICIPALITY = "municipality"
    PARK_AND_RIDE_SITE = "parkAndRideSite"
    RURAL_COUNTY = "ruralCounty"
    SEA = "sea"
    TOURIST_AREA = "touristArea"
    TRAFFIC_AREA = "trafficArea"
    URBAN_COUNTY = "urbanCounty"
    ORDER1_ADMINISTRATIVE_AREA = "order1AdministrativeArea"
    ORDER2_ADMINISTRATIVE_AREA = "order2AdministrativeArea"
    ORDER3_ADMINISTRATIVE_AREA = "order3AdministrativeArea"
    ORDER4_ADMINISTRATIVE_AREA = "order4AdministrativeArea"
    ORDER5_ADMINISTRATIVE_AREA = "order5AdministrativeArea"
    POLICE_FORCE_CONTROL_AREA = "policeForceControlArea"
    ROAD_OPERATOR_CONTROL_AREA = "roadOperatorControlArea"
    WATER_AREA = "waterArea"
    EXTENDED = "_extended"
