from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:hl7-org:v3"


class XRoleClassPayeePolicyRelationship(StrEnum):
    """
    abstDomain: A19395 (C-0-T11555-A19395-cpt).
    """

    COVPTY = "COVPTY"
    GUAR = "GUAR"
    PROV = "PROV"
    PRS = "PRS"
    POLHOLD = "POLHOLD"
