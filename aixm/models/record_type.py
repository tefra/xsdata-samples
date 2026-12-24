from __future__ import annotations

from dataclasses import dataclass

from aixm.models.record_type_type import RecordTypeType

__NAMESPACE__ = "http://www.isotc211.org/2005/gco"


@dataclass(kw_only=True)
class RecordType(RecordTypeType):
    class Meta:
        namespace = "http://www.isotc211.org/2005/gco"
