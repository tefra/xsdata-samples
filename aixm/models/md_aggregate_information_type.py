from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_object_type import AbstractObjectType
from aixm.models.ds_association_type_code_property_type import (
    DsAssociationTypeCodePropertyType,
)
from aixm.models.ds_initiative_type_code_property_type import (
    DsInitiativeTypeCodePropertyType,
)
from aixm.models.md_identifier_type import (
    CiCitationPropertyType,
    MdIdentifierPropertyType,
)

__NAMESPACE__ = "http://www.isotc211.org/2005/gmd"


@dataclass(kw_only=True)
class MdAggregateInformationType(AbstractObjectType):
    """
    Encapsulates the dataset aggregation information.
    """

    class Meta:
        name = "MD_AggregateInformation_Type"

    aggregate_data_set_name: CiCitationPropertyType | None = field(
        default=None,
        metadata={
            "name": "aggregateDataSetName",
            "type": "Element",
            "namespace": "http://www.isotc211.org/2005/gmd",
        },
    )
    aggregate_data_set_identifier: MdIdentifierPropertyType | None = field(
        default=None,
        metadata={
            "name": "aggregateDataSetIdentifier",
            "type": "Element",
            "namespace": "http://www.isotc211.org/2005/gmd",
        },
    )
    association_type: DsAssociationTypeCodePropertyType = field(
        metadata={
            "name": "associationType",
            "type": "Element",
            "namespace": "http://www.isotc211.org/2005/gmd",
        }
    )
    initiative_type: DsInitiativeTypeCodePropertyType | None = field(
        default=None,
        metadata={
            "name": "initiativeType",
            "type": "Element",
            "namespace": "http://www.isotc211.org/2005/gmd",
        },
    )
