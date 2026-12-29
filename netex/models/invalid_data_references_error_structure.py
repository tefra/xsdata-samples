from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .error_code_structure import ErrorCodeStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class InvalidDataReferencesErrorStructure(ErrorCodeStructure):
    """
    Type for InvalidDataReferencesError:. +SIRI v2.0.

    Attributes:
        invalid_ref: Invalid reference values encoountered.
    """

    invalid_ref: Sequence[str] = field(
        default_factory=list,
        metadata={
            "name": "InvalidRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
