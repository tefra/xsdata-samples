from __future__ import annotations

from enum import StrEnum


class PrincipalVoiceSymbol(StrEnum):
    HAUPTSTIMME = "Hauptstimme"
    NEBENSTIMME = "Nebenstimme"
    PLAIN = "plain"
    NONE = "none"
