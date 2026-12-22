from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.report_type_enumeration import ReportTypeEnumeration

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class ReportType:
    """
    Scope of incident - TPEG Pti27 ReportType.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"

    value: ReportTypeEnumeration = field(default=ReportTypeEnumeration.UNKNOWN)
