from __future__ import annotations

from dataclasses import dataclass, field

from lido.models.legal_body_ref_complex_type import LegalBodyRefComplexType
from lido.models.place_complex_type import PlaceComplexType
from lido.models.text_complex_type import TextComplexType

__NAMESPACE__ = "http://www.lido-schema.org"


@dataclass(kw_only=True)
class RepositorySetComplexType:
    """
    Defines identification and designation of the institution of custody
    and, possibly, indication of the exact location of the object.

    :ivar display_repository: A display element for designation and
        identification of the institution of custody, corresponding to
        elements contained by the <ns0:ref
        xmlns:ns0="http://www.tei-c.org/ns/1.0"
        target="#repositorySet">Repository/Location Set</ns0:ref>
        element.

        Possibly includes indication of the exact location of the
        object.

        Repeated for language variants only.

        - ab: Display Repository
        - ab: Free text
    :ivar repository_name:

        - ab: A wrapper for the identification and designation of the
          institution of custody, possibly with web link.
        - ab: Repository Name
        - ab: Controlled terminology

        Linked open authority file, for example, one of those aggregated
        in <ns0:ref xmlns:ns0="http://www.tei-c.org/ns/1.0"
        target="http://viaf.org/">VIAF</ns0:ref> or in <ns0:ref
        xmlns:ns0="http://www.tei-c.org/ns/1.0"
        target="https://www.wikidata.org/">Wikidata</ns0:ref>
    :ivar work_id:

        - ab: An unambiguous numeric or alphanumeric identification
          number assigned to the object/work by the institution of
          custody.
        - ab: Repository Work Identification Number
        - ab: Free text
    :ivar repository_location:

        - ab: A wrapper with structured information about the repository
          location or the geographic place of the object/work; recording
          the geographic location is especially relevant for stationary
          works, such as architectural built works, monumental works, or
          archeological sites.
        - ab: Repository/Location
    :ivar source_repository_set:

        - ab: A text element identifying the source of information about
          the repository or location of the entity in focus. Whenever
          possible, a published source should be given.
        - ab: Source Repository/Location Set
        - ab: Free text
    :ivar type_value:

        - ab: An attribute for the kind of repository or location as the
          current or former one.
        - ab: Controlled terminology

        LIDO Terminology for <ns0:ref
        xmlns:ns0="http://www.tei-c.org/ns/1.0"
        target="../../documents/terminology-recommendation.html#repositorySet_type">Type
        of Repository Set</ns0:ref>
    :ivar sortorder:
    """

    class Meta:
        name = "repositorySetComplexType"

    display_repository: list[TextComplexType] = field(
        default_factory=list,
        metadata={
            "name": "displayRepository",
            "type": "Element",
            "namespace": "http://www.lido-schema.org",
        },
    )
    repository_name: LegalBodyRefComplexType | None = field(
        default=None,
        metadata={
            "name": "repositoryName",
            "type": "Element",
            "namespace": "http://www.lido-schema.org",
        },
    )
    work_id: list[RepositorySetComplexType.WorkId] = field(
        default_factory=list,
        metadata={
            "name": "workID",
            "type": "Element",
            "namespace": "http://www.lido-schema.org",
        },
    )
    repository_location: PlaceComplexType | None = field(
        default=None,
        metadata={
            "name": "repositoryLocation",
            "type": "Element",
            "namespace": "http://www.lido-schema.org",
        },
    )
    source_repository_set: list[TextComplexType] = field(
        default_factory=list,
        metadata={
            "name": "sourceRepositorySet",
            "type": "Element",
            "namespace": "http://www.lido-schema.org",
        },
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
    class WorkId:
        """
        :ivar value:
        :ivar type_value: An attribute for the kind of custodian
            identification number, whether it is, for instance, an
            accession number or an inventory number.

            Controlled terminology

            LIDO Terminology for <ns0:ref
            xmlns:ns0="http://www.tei-c.org/ns/1.0"
            target="../../documents/terminology-recommendation.html#workID_type">Type
            of Work Identification Number</ns0:ref>
        :ivar sortorder:
        :ivar encodinganalog:
        :ivar label:
        """

        value: str = field()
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
        encodinganalog: str | None = field(
            default=None,
            metadata={
                "type": "Attribute",
                "namespace": "http://www.lido-schema.org",
            },
        )
        label: str | None = field(
            default=None,
            metadata={
                "type": "Attribute",
                "namespace": "http://www.lido-schema.org",
            },
        )
