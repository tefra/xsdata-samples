from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:hl7-org:v3"


class ActRelationshipTemporallyPertains(StrEnum):
    """
    abstDomain: A19587 (C-0-T10317-S10329-A19587-cpt).
    """

    SAE = "SAE"
    SAS = "SAS"
