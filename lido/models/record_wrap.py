from __future__ import annotations

from dataclasses import dataclass, field

from lido.models.concept_complex_type import ConceptComplexType
from lido.models.identifier_complex_type import IdentifierComplexType
from lido.models.legal_body_ref_complex_type import LegalBodyRefComplexType
from lido.models.object_set_complex_type import ObjectSetComplexType
from lido.models.record_info_set_complex_type import RecordInfoSetComplexType
from lido.models.rights_complex_type import RightsComplexType

__NAMESPACE__ = "http://www.lido-schema.org"


@dataclass(kw_only=True)
class RecordWrap:
    """
    A wrapper for information about this LIDO record, as well as other
    metadata, presentation and service information for the described
    object.

    Note that this section does not refer to any object or resource
    information, but to the source record only.

    Record Wrapper.

    :ivar record_id: An identifier for the record in the (local) system
        of the contributor.

        Repeated for identifiers from different sources.

        Record Identifier
    :ivar record_type:

        - ab: An index element for the kind of cataloging level chosen
          for the record in focus, whether the record is considered a
          single item, a constituent component of an item, or an object
          group.
        - ab: Record Type
        - ab: Controlled terminology

        LIDO Terminology for <ns0:ref
        xmlns:ns0="http://www.tei-c.org/ns/1.0"
        target="../../documents/terminology-recommendation.html#recordType">Record
        Type</ns0:ref>
    :ivar record_source:

        - ab: A set of elements identifying the source of information in
          this LIDO record, generally the repository or other
          institution.
        - ab: Record Source
    :ivar record_rights:

        - ab: A set of structured information about rights regarding the
          content provided in this LIDO record.
        - ab: Rights for Record
    :ivar record_info_set:

        - ab: A set of elements for metadata, presentation and service
          information for the described object.
        - ab: Record Metadata Information Set
    :ivar collection: A set of identifying and indexing information
        about the collection the object/work in focus is gathered into
        or is a member of.

        Collection applies to any accumulated group of physical or
        digital items, conceptually or physically brought together on
        the basis of a focal characteristic. Use cases for grouping
        items into a collection are various and may span curated
        holdings in museums, departmental collections, sets of items to
        be displayed in an exhibition, or aggregations bound informally
        for cataloging and retrieval purposes.

        Collection
    """

    class Meta:
        name = "recordWrap"
        namespace = "http://www.lido-schema.org"

    record_id: list[IdentifierComplexType] = field(
        default_factory=list,
        metadata={
            "name": "recordID",
            "type": "Element",
            "min_occurs": 1,
        },
    )
    record_type: ConceptComplexType = field(
        metadata={
            "name": "recordType",
            "type": "Element",
        }
    )
    record_source: list[RecordWrap.RecordSource] = field(
        default_factory=list,
        metadata={
            "name": "recordSource",
            "type": "Element",
            "min_occurs": 1,
        },
    )
    record_rights: list[RecordWrap.RecordRights] = field(
        default_factory=list,
        metadata={
            "name": "recordRights",
            "type": "Element",
        },
    )
    record_info_set: list[RecordInfoSetComplexType] = field(
        default_factory=list,
        metadata={
            "name": "recordInfoSet",
            "type": "Element",
        },
    )
    collection: list[ObjectSetComplexType] = field(
        default_factory=list,
        metadata={
            "type": "Element",
        },
    )

    @dataclass(kw_only=True)
    class RecordSource(LegalBodyRefComplexType):
        """
        :ivar type_value: An attribute for the kind of source of the
            record in focus.

            Note that this type attribute is primarily intended for use
            in application profiles.

            - ab: Controlled terminology
            - ab: To be determined by application profiles.
        :ivar sortorder:
        """

        type_value: str | None = field(
            default=None,
            metadata={
                "name": "type",
                "type": "Attribute",
                "namespace": "http://www.lido-schema.org",
            },
        )
        sortorder: int | None = field(
            default=None,
            metadata={
                "type": "Attribute",
                "namespace": "http://www.lido-schema.org",
            },
        )

    @dataclass(kw_only=True)
    class RecordRights(RightsComplexType):
        sortorder: int | None = field(
            default=None,
            metadata={
                "type": "Attribute",
                "namespace": "http://www.lido-schema.org",
            },
        )
