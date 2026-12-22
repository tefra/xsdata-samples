from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class InterchangeCode:
    """
    Identifier of SERVICE JOURNEY INTERCHANGE. (since SIRI 2.0).
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"

    value: str = field()
