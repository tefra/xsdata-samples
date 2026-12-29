from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassOrganisationRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    Organisation.
    """

    AUTHORITY = "Authority"
    GENERAL_ORGANISATION = "GeneralOrganisation"
    MANAGEMENT_AGENT = "ManagementAgent"
    ONLINE_SERVICE_OPERATOR = "OnlineServiceOperator"
    OPERATOR = "Operator"
    OTHER_ORGANISATION = "OtherOrganisation"
    RETAIL_CONSORTIUM = "RetailConsortium"
    SERVICED_ORGANISATION = "ServicedOrganisation"
    TRAVEL_AGENT = "TravelAgent"
