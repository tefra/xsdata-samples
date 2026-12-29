from __future__ import annotations

from dataclasses import dataclass

from ooxml.models.ct_oleobject_1 import CtOleobject1

__NAMESPACE__ = "urn:schemas-microsoft-com:office:office"


@dataclass(kw_only=True)
class Oleobject(CtOleobject1):
    class Meta:
        name = "OLEObject"
        namespace = "urn:schemas-microsoft-com:office:office"
