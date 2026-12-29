from __future__ import annotations

from dataclasses import dataclass

from ooxml.models.ct_dialogsheet import CtDialogsheet

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class Dialogsheet(CtDialogsheet):
    class Meta:
        name = "dialogsheet"
        namespace = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"
