from __future__ import annotations

from dataclasses import dataclass, field

from lido.models.administrative_metadata import AdministrativeMetadata
from lido.models.concept_complex_type import ConceptComplexType
from lido.models.descriptive_metadata import DescriptiveMetadata
from lido.models.identifier_complex_type import IdentifierComplexType

__NAMESPACE__ = "http://www.lido-schema.org"


@dataclass(kw_only=True)
class LidoComplexType:
    """
    Defines the metadata of an object/work.

    :ivar lido_rec_id: A unique LIDO record identification preferably
        composed of an identifier for the contributor, possibly taken
        from ISIL or a similar registry, and a record identification in
        the (local) system of the contributor. The identifier may or may
        not be persistent.

        For unique published and persistent identification of the object
        use <ns0:ref xmlns:ns0="http://www.tei-c.org/ns/1.0"
        target="#objectPublishedID">Published Object
        Identifier</ns0:ref>.

        Use <ns0:ref xmlns:ns0="http://www.tei-c.org/ns/1.0"
        target="#recordMetadataDate">Record Metadata Date</ns0:ref> for
        versioning.

        LIDO Metadata Record Identifier
    :ivar object_published_id: A published identifier of the object or
        work in focus. It is strongly recommended to provide a
        dereferenceable URI.

        Repeated for identifiers from different authority files or other
        sources. If there are multiple published identifiers use the
        <ns0:ref xmlns:ns0="http://www.tei-c.org/ns/1.0"
        target="#pref">preference</ns0:ref> attribute to mark the one
        preferred by the provider of the LIDO record.

        Published Object Identifier
    :ivar category: An index element for the broad category the
        object/work in focus belongs to.

        Examples may include human-made object or natural object.

        - ab: Category
        - ab: Controlled terminology

        LIDO Terminology for <ns0:ref
        xmlns:ns0="http://www.tei-c.org/ns/1.0"
        target="../../documents/terminology-recommendation.html#category">Category</ns0:ref>
    :ivar application_profile:

        - ab: A unique identification of the application profile used to
          create the LIDO record.
        - ab: Application Profile
    :ivar descriptive_metadata:
    :ivar administrative_metadata:
    :ivar relatedencoding:
    """

    class Meta:
        name = "lidoComplexType"

    lido_rec_id: list[IdentifierComplexType] = field(
        default_factory=list,
        metadata={
            "name": "lidoRecID",
            "type": "Element",
            "namespace": "http://www.lido-schema.org",
            "min_occurs": 1,
        },
    )
    object_published_id: list[IdentifierComplexType] = field(
        default_factory=list,
        metadata={
            "name": "objectPublishedID",
            "type": "Element",
            "namespace": "http://www.lido-schema.org",
        },
    )
    category: ConceptComplexType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.lido-schema.org",
        },
    )
    application_profile: IdentifierComplexType | None = field(
        default=None,
        metadata={
            "name": "applicationProfile",
            "type": "Element",
            "namespace": "http://www.lido-schema.org",
        },
    )
    descriptive_metadata: list[DescriptiveMetadata] = field(
        default_factory=list,
        metadata={
            "name": "descriptiveMetadata",
            "type": "Element",
            "namespace": "http://www.lido-schema.org",
            "min_occurs": 1,
        },
    )
    administrative_metadata: list[AdministrativeMetadata] = field(
        default_factory=list,
        metadata={
            "name": "administrativeMetadata",
            "type": "Element",
            "namespace": "http://www.lido-schema.org",
            "min_occurs": 1,
        },
    )
    relatedencoding: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://www.lido-schema.org",
        },
    )
