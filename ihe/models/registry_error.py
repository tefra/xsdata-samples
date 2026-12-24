from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "urn:oasis:names:tc:ebxml-regrep:xsd:rs:3.0"


@dataclass(kw_only=True)
class RegistryError:
    class Meta:
        namespace = "urn:oasis:names:tc:ebxml-regrep:xsd:rs:3.0"

    value: str = field()
    code_context: str = field(
        metadata={
            "name": "codeContext",
            "type": "Attribute",
        }
    )
    error_code: str = field(
        metadata={
            "name": "errorCode",
            "type": "Attribute",
        }
    )
    severity: str = field(
        default="urn:oasis:names:tc:ebxml-regrep:ErrorSeverityType:Error",
        metadata={
            "type": "Attribute",
        },
    )
    location: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
