from __future__ import annotations

from dataclasses import dataclass, field

from .error_code_structure import ErrorCodeStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class CapabilityNotSupportedErrorStructure(ErrorCodeStructure):
    """
    Type for Error: Service does not support requested capability.

    Attributes:
        capability_ref: Id of capabiliuty that is not supported.
    """

    capability_ref: str | None = field(
        default=None,
        metadata={
            "name": "CapabilityRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
