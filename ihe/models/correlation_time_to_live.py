from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDuration

__NAMESPACE__ = "urn:ihe:iti:xcpd:2009"


@dataclass(kw_only=True)
class CorrelationTimeToLive:
    class Meta:
        namespace = "urn:ihe:iti:xcpd:2009"

    value: XmlDuration = field()
