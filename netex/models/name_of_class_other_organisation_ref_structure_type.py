from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassOtherOrganisationRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    OtherOrganisation.
    """

    GENERAL_ORGANISATION = "GeneralOrganisation"
    MANAGEMENT_AGENT = "ManagementAgent"
    OTHER_ORGANISATION = "OtherOrganisation"
    SERVICED_ORGANISATION = "ServicedOrganisation"
    TRAVEL_AGENT = "TravelAgent"
