from __future__ import annotations

from dataclasses import dataclass

from ooxml.models.ct_sources import CtSources

__NAMESPACE__ = (
    "http://schemas.openxmlformats.org/officeDocument/2006/bibliography"
)


@dataclass(kw_only=True)
class Sources(CtSources):
    class Meta:
        namespace = "http://schemas.openxmlformats.org/officeDocument/2006/bibliography"
