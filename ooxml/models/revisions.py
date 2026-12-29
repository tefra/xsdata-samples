from __future__ import annotations

from dataclasses import dataclass

from ooxml.models.ct_revisions import CtRevisions

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class Revisions(CtRevisions):
    class Meta:
        name = "revisions"
        namespace = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"
