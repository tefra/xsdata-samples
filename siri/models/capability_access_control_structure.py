from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class CapabilityAccessControlStructure:
    """
    Type for Common Access control capabilities.

    :ivar request_checking: Whether access control of requests is
        supported. Default is 'false'.
    """

    request_checking: bool = field(
        default=False,
        metadata={
            "name": "RequestChecking",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
