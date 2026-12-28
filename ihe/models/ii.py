from __future__ import annotations

from dataclasses import dataclass, field

from ihe.models.any import AnyType

__NAMESPACE__ = "urn:hl7-org:v3"


@dataclass(kw_only=True)
class Ii(AnyType):
    """
    An identifier that uniquely identifies a thing or object.

    Examples are object identifier for HL7 RIM objects, medical record
    number, order id, service catalog item id, Vehicle Identification
    Number (VIN), etc. Instance identifiers are defined based on ISO object
    identifiers.

    Parameters
    ----------
    root
        A unique identifier that guarantees the global uniqueness of the
        instance identifier. The root alone may be the entire instance
        identifier.
    extension
        A character string as a unique identifier within the scope of the
        identifier root.
    assigning_authority_name
        A human readable name or mnemonic for the assigning authority. This
        name may be provided solely for the convenience of unaided humans
        interpreting an  value and can have no computational meaning. Note:
        no automated processing must depend on the assigning authority name
        to be present in any form.
    displayable
        Specifies if the identifier is intended for human display and data
        entry (displayable = true) as opposed to pure machine interoperation
        (displayable = false).
    """

    class Meta:
        name = "II"

    root: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "pattern": r"^(?:[0-2](\.(0|[1-9][0-9]*))*|[0-9a-zA-Z]{8}-[0-9a-zA-Z]{4}-[0-9a-zA-Z]{4}-[0-9a-zA-Z]{4}-[0-9a-zA-Z]{12}|[A-Za-z][A-Za-z0-9\-]*)$",
        },
    )
    extension: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "min_length": 1,
        },
    )
    assigning_authority_name: str | None = field(
        default=None,
        metadata={
            "name": "assigningAuthorityName",
            "type": "Attribute",
            "min_length": 1,
        },
    )
    displayable: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "pattern": r"^(?:true|false)$",
        },
    )
