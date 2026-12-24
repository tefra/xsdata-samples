from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:hl7-org:v3"


class ActRelationshipPosting(StrEnum):
    """
    abstDomain: A19609 (C-0-T10317-S10329-A14900-A19609-cpt).
    """

    CREDIT = "CREDIT"
    DEBIT = "DEBIT"
