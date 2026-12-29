from __future__ import annotations

from dataclasses import dataclass, field

from .external_object_ref_structure import ExternalObjectRefStructure
from .type_of_value_version_structure import TypeOfValueVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class DataSourceVersionStructure(TypeOfValueVersionStructure):
    """
    Type for DATA SOURCE.

    Attributes:
        email: Contact email for data queries.
        data_licence_code: Data Licence identifier. +v1.2.2
        data_licence_url: URL for Data Licence +v1.2.2
    """

    class Meta:
        name = "DataSource_VersionStructure"

    email: str | None = field(
        default=None,
        metadata={
            "name": "Email",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    data_licence_code: ExternalObjectRefStructure | None = field(
        default=None,
        metadata={
            "name": "DataLicenceCode",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    data_licence_url: str | None = field(
        default=None,
        metadata={
            "name": "DataLicenceUrl",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
