from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.error_code_structure import ErrorCodeStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class UnapprovedKeyAccessStructure(ErrorCodeStructure):
    """
    Type for Error: UnapprovedKey (since SIRI 2.0).

    :ivar key: User key.
    """

    key: str | None = field(
        default=None,
        metadata={
            "name": "Key",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
