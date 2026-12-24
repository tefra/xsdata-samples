from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:hl7-org:v3"


class XRoleClassCoverageInvoice(StrEnum):
    """
    abstDomain: A14013 (C-0-T11555-A14013-cpt).
    """

    PAYOR = "PAYOR"
    PAYEE = "PAYEE"
