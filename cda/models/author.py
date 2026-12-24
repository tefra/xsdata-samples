from __future__ import annotations

from dataclasses import dataclass

from cda.models.pocd_mt000040_author import PocdMt000040Author

__NAMESPACE__ = "urn:hl7-org:sdtc"


@dataclass(kw_only=True)
class Author(PocdMt000040Author):
    class Meta:
        name = "author"
        namespace = "urn:hl7-org:sdtc"
