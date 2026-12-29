from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


class StPaneState(StrEnum):
    SPLIT = "split"
    FROZEN = "frozen"
    FROZEN_SPLIT = "frozenSplit"
