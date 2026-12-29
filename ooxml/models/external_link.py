from __future__ import annotations

from dataclasses import dataclass

from ooxml.models.ct_external_link import CtExternalLink

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class ExternalLink(CtExternalLink):
    class Meta:
        name = "externalLink"
        namespace = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"
