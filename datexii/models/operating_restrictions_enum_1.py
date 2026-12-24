from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/parking"


class OperatingRestrictionsEnum1(StrEnum):
    CARPOOL_ONLY = "carpoolOnly"
    COMMERCIAL_VEHICLE_ONLY = "commercialVehicleOnly"
    FREE_PARKING = "freeParking"
    BUS_ONLY = "busOnly"
    BUS_STOP = "busStop"
    DISABLED_PERSON_PERMIT_ONLY = "disabledPersonPermitOnly"
    ELECTRIC_VEHICLE_ONLY = "electricVehicleOnly"
    GOVERNMENT_VEHICLE_ONLY = "governmentVehicleOnly"
    LOADING_ZONE = "loadingZone"
    LOADING_ZONE_COMMERCIAL = "loadingZoneCommercial"
    MEDIA = "media"
    RESIDENTIAL_PERMIT_ONLY = "residentialPermitOnly"
    SNOW = "snow"
    STREET_CLEANING = "streetCleaning"
    PARKING_TIME_LIMIT = "parkingTimeLimit"
    TAXI_ONLY = "taxiOnly"
    VALET_ONLY = "valetOnly"
    NO_PARKING = "noParking"
    NO_WAITING = "noWaiting"
    TEMPORARY_PARKING = "temporaryParking"
    EXTENDED = "_extended"
