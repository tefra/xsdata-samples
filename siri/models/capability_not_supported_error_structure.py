from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.error_code_structure import ErrorCodeStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class CapabilityNotSupportedErrorStructure(ErrorCodeStructure):
    """
    Type for Error: Service does not support requested capability.

    :ivar capability_ref: Id of capability that is not supported.
    """

    capability_ref: str | None = field(
        default=None,
        metadata={
            "name": "CapabilityRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
