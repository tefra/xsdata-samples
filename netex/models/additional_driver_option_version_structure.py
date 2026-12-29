from __future__ import annotations

from dataclasses import dataclass, field

from .additional_driver_type_enumeration import AdditionalDriverTypeEnumeration
from .driver_type_fee_basis_enumeration import DriverTypeFeeBasisEnumeration
from .rental_option_version_structure import RentalOptionVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class AdditionalDriverOptionVersionStructure(RentalOptionVersionStructure):
    """
    Type for ADDITIONAL DRIVER OPTION.

    Attributes:
        additional_driver: Additional driver options.
        driver_fee_basis: Additional driver options.
        number_ofdrivers: Maximum number of drivers allowed.
    """

    class Meta:
        name = "AdditionalDriverOption_VersionStructure"

    additional_driver: AdditionalDriverTypeEnumeration | None = field(
        default=None,
        metadata={
            "name": "AdditionalDriver",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "none",
        },
    )
    driver_fee_basis: DriverTypeFeeBasisEnumeration | None = field(
        default=None,
        metadata={
            "name": "DriverFeeBasis",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "perAddtionalDriver",
        },
    )
    number_ofdrivers: int | None = field(
        default=None,
        metadata={
            "name": "NumberOFDrivers",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
