from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class OrganisationRoleEnumeration(StrEnum):
    """
    Allowed values for RELATED ORGANISATION role. +v1.2.2.

    Attributes:
        SUBSIDIARY: Related ORGANISATION is a subsidiary of this
            organisation.
        OWNER: Related ORGANISATION owns this organisation.
        COLLABORATOR: Related ORGANISATION collaborates with this
            organisation.
        CONTRACT_ISSUER: Related ORGANISATION contracts to this
            organisation to supply it.
        SUBCONTRACTOR: Related ORGANISATION services contracts for this
            organisation..
        REGULATOR: Related ORGANISATION regulates this organisation.
        STATUTORY_RESPONSIBILITY: Related ORGANISATION is subject to
            regulation by this organisation.
        DISTRIBUTOR: Related ORGANISATION distributes products for this
            organisation.
        SUPPLIER: Related ORGANISATION supplies products or services to
            this organisation.
        OTHER: Other role type ORGANISATION.
    """

    SUBSIDIARY = "subsidiary"
    OWNER = "owner"
    COLLABORATOR = "collaborator"
    CONTRACT_ISSUER = "contractIssuer"
    SUBCONTRACTOR = "subcontractor"
    REGULATOR = "regulator"
    STATUTORY_RESPONSIBILITY = "statutoryResponsibility"
    DISTRIBUTOR = "distributor"
    SUPPLIER = "supplier"
    OTHER = "other"
