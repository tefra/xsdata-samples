from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class FilterByInterchangeRef:
    """
    Whether results can be filtered by SERVICE JOURNEY INTERCHANGE.

    Default is 'false'.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"

    value: bool = field(default=False)
