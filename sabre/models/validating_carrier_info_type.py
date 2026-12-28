from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://www.opentravel.org/OTA/2003/05"


@dataclass(kw_only=True)
class ValidatingCarrierInfoType:
    """
    Attributes:
        default: Default validating carrier code
        alternate: Alternate validating carrier code
        settlement_method:
        new_vcx_process:
    """

    default: ValidatingCarrierInfoType.Default | None = field(
        default=None,
        metadata={
            "name": "Default",
            "type": "Element",
            "namespace": "http://www.opentravel.org/OTA/2003/05",
        },
    )
    alternate: list[ValidatingCarrierInfoType.Alternate] = field(
        default_factory=list,
        metadata={
            "name": "Alternate",
            "type": "Element",
            "namespace": "http://www.opentravel.org/OTA/2003/05",
            "max_occurs": 24,
        },
    )
    settlement_method: str | None = field(
        default=None,
        metadata={
            "name": "SettlementMethod",
            "type": "Attribute",
            "min_length": 3,
            "max_length": 3,
        },
    )
    new_vcx_process: bool | None = field(
        default=None,
        metadata={
            "name": "NewVcxProcess",
            "type": "Attribute",
        },
    )

    @dataclass(kw_only=True)
    class Default:
        country: list[ValidatingCarrierInfoType.Default.Country] = field(
            default_factory=list,
            metadata={
                "name": "Country",
                "type": "Element",
                "namespace": "http://www.opentravel.org/OTA/2003/05",
            },
        )
        code: str | None = field(
            default=None,
            metadata={
                "name": "Code",
                "type": "Attribute",
                "pattern": r"^(?:[A-Z][0-9A-Z]|[0-9A-Z][A-Z][0-9A-Z]?|[A-Za-z]{0})$",
            },
        )

        @dataclass(kw_only=True)
        class Country:
            code: str = field(
                metadata={
                    "name": "Code",
                    "type": "Attribute",
                    "pattern": r"^(?:[a-zA-Z]{2})$",
                }
            )

    @dataclass(kw_only=True)
    class Alternate:
        country: list[ValidatingCarrierInfoType.Alternate.Country] = field(
            default_factory=list,
            metadata={
                "name": "Country",
                "type": "Element",
                "namespace": "http://www.opentravel.org/OTA/2003/05",
            },
        )
        code: str | None = field(
            default=None,
            metadata={
                "name": "Code",
                "type": "Attribute",
                "pattern": r"^(?:[0-9A-Z]{2,3})$",
            },
        )

        @dataclass(kw_only=True)
        class Country:
            code: str = field(
                metadata={
                    "name": "Code",
                    "type": "Attribute",
                    "pattern": r"^(?:[a-zA-Z]{2})$",
                }
            )
