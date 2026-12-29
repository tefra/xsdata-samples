from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TelephoneContactStructure:
    """
    A telephone number, using GovTalk constructs.

    Attributes:
        tel_national_number: Full telephone number including STD prefix.
        tel_extension_number: Any additional extension number.
        tel_country_code: Two character country prefix, e.g. 44 for UK.
    """

    tel_national_number: str = field(
        metadata={
            "name": "TelNationalNumber",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "pattern": r"^(?:[0-9 /-]{1,20})$",
        }
    )
    tel_extension_number: str | None = field(
        default=None,
        metadata={
            "name": "TelExtensionNumber",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "pattern": r"^(?:[0-9]{1,6})$",
        },
    )
    tel_country_code: str | None = field(
        default=None,
        metadata={
            "name": "TelCountryCode",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "pattern": r"^(?:[0-9]{1,3})$",
        },
    )
