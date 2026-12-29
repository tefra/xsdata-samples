from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


class StOleUpdate(StrEnum):
    OLEUPDATE_ALWAYS = "OLEUPDATE_ALWAYS"
    OLEUPDATE_ONCALL = "OLEUPDATE_ONCALL"
