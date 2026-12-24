from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:hl7-org:v3"


class XActRelationshipDocument(StrEnum):
    """
    abstDomain: A11610 (C-0-T10317-A11610-cpt).
    """

    APND = "APND"
    RPLC = "RPLC"
    XFRM = "XFRM"
