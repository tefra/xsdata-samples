from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.service_condition_enumeration import (
    ServiceConditionEnumeration,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class Condition:
    """
    Classification of effect on service.

    TPEG PTS043 ServiceStatus.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"

    value: ServiceConditionEnumeration = field()
