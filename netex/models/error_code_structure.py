from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class ErrorCodeStructure:
    """
    Type for Error Code.

    Attributes:
        error_text: Addtional Description of error. This allows a
            descripotion to be supplied when the Error code is used in a
            specific WSDL fault, rather than within a general error
            condition.
        number: Error code number associated with error.
    """

    error_text: str | None = field(
        default=None,
        metadata={
            "name": "ErrorText",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    number: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
