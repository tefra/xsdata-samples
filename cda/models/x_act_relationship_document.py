from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:hl7-org:v3"


class XActRelationshipDocument(StrEnum):
    """
    abstDomain: V11610 (C-0-D10317-V11610-cpt).
    """

    RPLC = "RPLC"
    APND = "APND"
    XFRM = "XFRM"
