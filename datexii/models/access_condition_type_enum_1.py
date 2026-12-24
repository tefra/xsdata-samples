from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/trafficRegulation"


class AccessConditionTypeEnum1(StrEnum):
    ACCESS_ONLY = "accessOnly"
    DESTINATION_TRAFFIC = "destinationTraffic"
    LOADING_AND_UNLOADING = "loadingAndUnloading"
    NECESSARY_HOSPITAL_AND_DOCTOR_CONSULTATIONS = (
        "necessaryHospitalAndDoctorConsultations"
    )
    PASSENGER_LOADING_AND_UNLOADING = "passengerLoadingAndUnloading"
    SOCIAL_AND_CARE_SUPPORT_SERVICES = "socialAndCareSupportServices"
    SOURCE_AND_DESTINATION_TRAFFIC = "sourceAndDestinationTraffic"
    SOURCE_TRAFFIC = "sourceTraffic"
    THROUGH_TRAFFIC = "throughTraffic"
    SNOW_CHAINS_COMPULSORY = "snowChainsCompulsory"
    EXTENDED = "_extended"
