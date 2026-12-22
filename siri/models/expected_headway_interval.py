from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDuration

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class ExpectedHeadwayInterval:
    """
    For frequency based services, expected interval between vehicles at
    stop.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"

    value: XmlDuration = field(
        metadata={
            "min_inclusive": XmlDuration("PT0S"),
        }
    )
