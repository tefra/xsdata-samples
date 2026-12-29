from __future__ import annotations

from dataclasses import dataclass

from ooxml.models.ct_metadata import CtMetadata

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class Metadata(CtMetadata):
    class Meta:
        name = "metadata"
        namespace = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"
