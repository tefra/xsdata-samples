from __future__ import annotations

from dataclasses import dataclass, field
from decimal import Decimal

from xsdata.models.datatype import XmlDuration

from .entity_in_version_structure import DataManagedObjectStructure
from .multilingual_string import MultilingualString

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class AccountableElementStructure(DataManagedObjectStructure):
    """
    Type for ACCOUNTABLE ELEMENT.

    Attributes:
        description: Description of ACCOUNTABLE ELEMENT.
        accounting_time: How long a time should be used for the the
            ACCOUNTABLE ELEMENT.
        accounting_factor: Accounting Factor to use for the the
            ACCOUNTABLE ELEMENT.
        preparation_duration: Time to prepare ACCOUNTABLE ELEMENT.
        finishing_duration: Time to complete ACCOUNTABLE ELEMENT.
    """

    description: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "Description",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    accounting_time: XmlDuration | None = field(
        default=None,
        metadata={
            "name": "AccountingTime",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    accounting_factor: Decimal | None = field(
        default=None,
        metadata={
            "name": "AccountingFactor",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    preparation_duration: XmlDuration | None = field(
        default=None,
        metadata={
            "name": "PreparationDuration",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    finishing_duration: XmlDuration | None = field(
        default=None,
        metadata={
            "name": "FinishingDuration",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
