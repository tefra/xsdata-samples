from __future__ import annotations

from dataclasses import dataclass

from ooxml.models.ct_worksheet import CtWorksheet

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class Worksheet(CtWorksheet):
    class Meta:
        name = "worksheet"
        namespace = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"
