from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:hl7-org:v3"


class RoleLinkType(StrEnum):
    """
    vocSet: D11603 (C-0-D11603-cpt).
    """

    REL = "REL"
    BACKUP = "BACKUP"
    DIRAUTH = "DIRAUTH"
    INDAUTH = "INDAUTH"
    PART = "PART"
    REPL = "REPL"
