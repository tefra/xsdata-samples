from __future__ import annotations

from dataclasses import dataclass

from cda.models.ed import Ed

__NAMESPACE__ = "urn:hl7-org:sdtc"


@dataclass(kw_only=True)
class Text(Ed):
    class Meta:
        name = "text"
        namespace = "urn:hl7-org:sdtc"
