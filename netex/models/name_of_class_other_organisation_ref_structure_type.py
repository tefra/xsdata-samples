from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassOtherOrganisationRefStructureType(StrEnum):
    GENERAL_ORGANISATION = "GeneralOrganisation"
    MANAGEMENT_AGENT = "ManagementAgent"
    OTHER_ORGANISATION = "OtherOrganisation"
    SERVICED_ORGANISATION = "ServicedOrganisation"
    TRAVEL_AGENT = "TravelAgent"
