from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class CheckConnectionLinkRef:
    """
    If access control is supported, whether access control by CONNECTION
    link is supported.

    Default is 'true'.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"

    value: bool = field(default=True)
