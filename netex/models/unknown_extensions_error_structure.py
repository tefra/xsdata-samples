from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .error_code_structure import ErrorCodeStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class UnknownExtensionsErrorStructure(ErrorCodeStructure):
    """
    Type for Unknown Extensions Error:. +SIRI v2.0.

    Attributes:
        extension_name: Name of the unknown encountered extensions.
    """

    extension_name: Sequence[str] = field(
        default_factory=list,
        metadata={
            "name": "ExtensionName",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
