from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:hl7-org:v3"


class XActRelationshipRelatedAuthorizations(StrEnum):
    """
    abstDomain: A19825 (C-0-T10317-A19825-cpt).
    """

    AUTH = "AUTH"
    REFR = "REFR"
