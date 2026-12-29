from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


class StDocProtect(StrEnum):
    NONE = "none"
    READ_ONLY = "readOnly"
    COMMENTS = "comments"
    TRACKED_CHANGES = "trackedChanges"
    FORMS = "forms"
