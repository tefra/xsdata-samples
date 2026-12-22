from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.severity_enumeration import SeverityEnumeration

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class Severity:
    """
    Severity of Incident - TPEG Pti26.

    Default is 'normal'.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"

    value: SeverityEnumeration = field(default=SeverityEnumeration.NORMAL)
