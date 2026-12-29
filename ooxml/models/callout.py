from __future__ import annotations

from dataclasses import dataclass

from ooxml.models.ct_callout import CtCallout

__NAMESPACE__ = "urn:schemas-microsoft-com:office:office"


@dataclass(kw_only=True)
class Callout(CtCallout):
    class Meta:
        name = "callout"
        namespace = "urn:schemas-microsoft-com:office:office"
