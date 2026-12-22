from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.interchange_status_enumeration import (
    InterchangeStatusEnumeration,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class InterchangeStatusType:
    """
    Status of a SERVICE JOURNEY INTERCHANGE - TPEG Pti31 InterchangeStatus.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"

    value: InterchangeStatusEnumeration = field(
        default=InterchangeStatusEnumeration.UNKNOWN
    )
