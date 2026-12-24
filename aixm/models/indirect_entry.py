from __future__ import annotations

from dataclasses import dataclass

from aixm.models.indirect_entry_type import IndirectEntryType

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class IndirectEntry(IndirectEntryType):
    class Meta:
        name = "indirectEntry"
        namespace = "http://www.opengis.net/gml/3.2"
