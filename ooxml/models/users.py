from __future__ import annotations

from dataclasses import dataclass

from ooxml.models.ct_users import CtUsers

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class Users(CtUsers):
    class Meta:
        name = "users"
        namespace = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"
