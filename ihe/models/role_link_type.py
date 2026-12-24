from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:hl7-org:v3"


class RoleLinkType(StrEnum):
    """
    vocSet: T11603 (C-0-T11603-cpt).
    """

    REL = "REL"
    IDENT = "IDENT"
    DIRAUTH = "DIRAUTH"
    INDAUTH = "INDAUTH"
    PART = "PART"
    BACKUP = "BACKUP"
    REPL = "REPL"
