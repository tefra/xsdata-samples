from __future__ import annotations

from dataclasses import dataclass

from ooxml.models.ct_extrusion import CtExtrusion

__NAMESPACE__ = "urn:schemas-microsoft-com:office:office"


@dataclass(kw_only=True)
class Extrusion(CtExtrusion):
    class Meta:
        name = "extrusion"
        namespace = "urn:schemas-microsoft-com:office:office"
