from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


class StProofErr(StrEnum):
    SPELL_START = "spellStart"
    SPELL_END = "spellEnd"
    GRAM_START = "gramStart"
    GRAM_END = "gramEnd"
