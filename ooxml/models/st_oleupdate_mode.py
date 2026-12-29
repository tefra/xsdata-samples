from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:schemas-microsoft-com:office:office"


class StOleupdateMode(StrEnum):
    ALWAYS = "Always"
    ON_CALL = "OnCall"
