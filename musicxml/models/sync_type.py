from __future__ import annotations

from enum import StrEnum


class SyncType(StrEnum):
    NONE = "none"
    TEMPO = "tempo"
    MOSTLY_TEMPO = "mostly-tempo"
    MOSTLY_EVENT = "mostly-event"
    EVENT = "event"
    ALWAYS_EVENT = "always-event"
