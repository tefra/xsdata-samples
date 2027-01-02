from __future__ import annotations

from dataclasses import dataclass, field

from lido.models.identifier_complex_type import IdentifierComplexType
from lido.models.text_complex_type import TextComplexType
from lido.models.web_resource_complex_type import WebResourceComplexType

__NAMESPACE__ = "http://www.lido-schema.org"


@dataclass(kw_only=True)
class RecordInfoSetComplexType:
    """
    - ab: Defines metadata, presentation and service information for the
      described object.
    - ab: The metadata information contains the reference to the
      "lido"-metadata set but may also be constituted by reference to an
      "object data sheet" in an online database.

    :ivar record_info_id: An identifier for the metadata.

        Repeated for identifiers from different sources.

        Record Info Identifier
    :ivar record_info_link:

        - ab: A text element providing an URL for access to metadata,
          presentation or service information.
        - ab: Record Info Link
        - ab: Free text
    :ivar record_metadata_date:

        - ab: Expression of the date and possibly time of the metadata,
          presentation or service information. The encoding of the
          date/time should conform to ISO 8601.
        - ab: Record Metadata Date
        - ab: Controlled format

        <ns0:ref xmlns:ns0="http://www.tei-c.org/ns/1.0"
        target="https://www.iso.org/iso-8601-date-and-time-format.html">ISO
        8601: Representation of dates and times</ns0:ref>.
    :ivar type_value: An attribute indicating the scope of metadata
        information, presentation information or service information
        contained in the element set.

        <ns0:ab xmlns:ns0="http://www.tei-c.org/ns/1.0"
        type="dataValues"/>
    :ivar sortorder:
    """

    class Meta:
        name = "recordInfoSetComplexType"

    record_info_id: list[IdentifierComplexType] = field(
        default_factory=list,
        metadata={
            "name": "recordInfoID",
            "type": "Element",
            "namespace": "http://www.lido-schema.org",
        },
    )
    record_info_link: list[WebResourceComplexType] = field(
        default_factory=list,
        metadata={
            "name": "recordInfoLink",
            "type": "Element",
            "namespace": "http://www.lido-schema.org",
        },
    )
    record_metadata_date: list[RecordInfoSetComplexType.RecordMetadataDate] = (
        field(
            default_factory=list,
            metadata={
                "name": "recordMetadataDate",
                "type": "Element",
                "namespace": "http://www.lido-schema.org",
            },
        )
    )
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
    class RecordMetadataDate(TextComplexType):
        """
        :ivar type_value: An attribute indicating the point in time
            either for creation or modification date of the containing
            <ns0:ref xmlns:ns0="http://www.tei-c.org/ns/1.0"
            target="#recordInfoSet">Record Info Set</ns0:ref>.

            Examples are created or modified.

            Controlled terminology

            LIDO Terminology for <ns0:ref
            xmlns:ns0="http://www.tei-c.org/ns/1.0"
            target="../../documents/terminology-recommendation.html#recordMetadataDate_type">Type
            of Record Metadata Date</ns0:ref>
        :ivar source:
        """

        type_value: str | None = field(
            default=None,
            metadata={
                "name": "type",
                "type": "Attribute",
                "namespace": "http://www.lido-schema.org",
            },
        )
        source: str | None = field(
            default=None,
            metadata={
                "type": "Attribute",
                "namespace": "http://www.lido-schema.org",
            },
        )
