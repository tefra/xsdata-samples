from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class OrganisationTypeEnumeration(StrEnum):
    """
    Allowed values for ORGANISATION TYPE.

    Attributes:
        AUTHORITY: ORGANISATION is a Transport Authority or Agency.
        OPERATOR: ORGANISATION is a Public Transport OPERATOR.
        RAIL_OPERATOR: ORGANISATION is a Rail OPERATOR.
        RAIL_FREIGHT_OPERATOR: ORGANISATION is a rail freight OPERATOR.
        STATUTORY_BODY: ORGANISATION is a statutory body or government
            department.
        FACILITY_OPERATOR: ORGANISATION operates a facility such as a
            station.
        TRAVEL_AGENT: ORGANISATION is a Travel Agent.
        SERVICED_ORGANISATION: ORGANISATION is a business or
            organisation served by public transport.
        RETAIL_CONSORTIUM: ORGANISATION is a trade association
            representing independent retailers.
        ALTERNATIVE_MODE_OPERATOR: ORGANISATION is a transport OPERATOR.
        ONLINE_PROVIDER: ORGANISATION is a third party online service.
        OTHER: Other type of ORGANISATION.
    """

    AUTHORITY = "authority"
    OPERATOR = "operator"
    RAIL_OPERATOR = "railOperator"
    RAIL_FREIGHT_OPERATOR = "railFreightOperator"
    STATUTORY_BODY = "statutoryBody"
    FACILITY_OPERATOR = "facilityOperator"
    TRAVEL_AGENT = "travelAgent"
    SERVICED_ORGANISATION = "servicedOrganisation"
    RETAIL_CONSORTIUM = "retailConsortium"
    ALTERNATIVE_MODE_OPERATOR = "alternativeModeOperator"
    ONLINE_PROVIDER = "onlineProvider"
    OTHER = "other"
