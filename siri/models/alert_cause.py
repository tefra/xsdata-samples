from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.alert_cause_enumeration import AlertCauseEnumeration

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class AlertCause:
    """
    TPEG Pts38: AlertCause.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"

    value: AlertCauseEnumeration = field()
