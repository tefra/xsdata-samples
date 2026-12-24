from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:hl7-org:v3"


class RoleClassCoveredParty(StrEnum):
    """
    specDomain: S14011 (C-0-T11555-S13940-A19313-A19316-A10416-S14011-cpt).
    """

    NAMED = "NAMED"
    DEPEN = "DEPEN"
    INDIV = "INDIV"
    SUBSCR = "SUBSCR"
    COVPTY = "COVPTY"
    CLAIM = "CLAIM"
    PROG = "PROG"
