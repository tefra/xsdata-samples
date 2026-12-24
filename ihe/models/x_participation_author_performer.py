from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:hl7-org:v3"


class XParticipationAuthorPerformer(StrEnum):
    """
    abstDomain: A19080 (C-0-T10901-A19080-cpt).
    """

    AUT = "AUT"
    PRF = "PRF"
