from __future__ import annotations

from dataclasses import dataclass, field

from lido.models.appellation_complex_type import AppellationComplexType
from lido.models.concept_complex_type import ConceptComplexType
from lido.models.gml_complex_type import GmlComplexType
from lido.models.identifier_complex_type import IdentifierComplexType
from lido.models.lang_value import LangValue

__NAMESPACE__ = "http://www.lido-schema.org"


@dataclass(kw_only=True)
class PlaceComplexType:
    """
    Defines information about a place.

    :ivar place_id: An identifier for the place.

        Repeatable for identifiers from different authority files or
        other sources. The recommended method, however, is to reference
        equivalent resources using the <ns0:ref
        xmlns:ns0="http://www.tei-c.org/ns/1.0"
        target="https://www.w3.org/TR/owl-ref/#sameAs-def">owl:sameAs</ns0:ref>
        property, stating that two or more URIs identify the same
        individual entity.

        Place Identifier
    :ivar w3_org_2002_07_owl_element:
    :ivar name_place_set: A set of one or more names for a place, and
        the source from which it is taken.

        Repeated to record different sources for multiple appellations.

        Place Name Set
    :ivar gml:

        - ab: A set of structured information containing a georeference
          of the place using the GML specification.

        For further documentation on GML refer to <ns0:ref
        xmlns:ns0="http://www.tei-c.org/ns/1.0"
        target="http://www.opengis.net/gml/">http://www.opengis.net/gml/</ns0:ref>.

        - ab: Geography Markup Language
        - ab: GML elements

        Refer to <ns0:ref xmlns:ns0="http://www.tei-c.org/ns/1.0"
        target="https://www.ogc.org/standards/gml">Geography Markup
        Language (OGC)</ns0:ref>
    :ivar part_of_place:

        - ab: A set of structured information about a place that is the
          broader context for the place in focus, such as the district,
          state, or nation to which a city belongs.
        - ab: Part of Place
    :ivar place_classification: An index element indicating the kind of
        place based on political or physical division, including
        physical features such as pieces of land or bodies of water, or
        mobile objects such as ships.

        Examples may be country or city for a political unit, or forest
        or river for a physical feature.

        Note that "political unit" here includes administrative
        territorial entities. Place Classification may hold index terms
        similar to the values for "political entity" and "geographical
        entity", thus superseding these attributes. However, they may
        still be in use alternatively or for stating explicitly that an
        entity is of type either "political" or "geographical",
        corresponding, for instance, to the TGN Record Types <ns0:ref
        xmlns:ns0="http://www.tei-c.org/ns/1.0"
        target="http://vocab.getty.edu/ontology#AdminPlaceConcept">"administrative"</ns0:ref>
        and <ns0:ref xmlns:ns0="http://www.tei-c.org/ns/1.0"
        target="http://vocab.getty.edu/ontology#PhysPlaceConcept">"physical"</ns0:ref>.

        - ab: Place Classification
        - ab: Controlled terminology

        Linked open vocabulary for <ns0:ref
        xmlns:ns0="http://www.tei-c.org/ns/1.0"
        target="../../documents/terminology-recommendation.html#placeClassification">Place
        Classification</ns0:ref>
    :ivar political_entity:
    :ivar geographical_entity:
    """

    class Meta:
        name = "placeComplexType"

    place_id: list[IdentifierComplexType] = field(
        default_factory=list,
        metadata={
            "name": "placeID",
            "type": "Element",
            "namespace": "http://www.lido-schema.org",
        },
    )
    w3_org_2002_07_owl_element: list[object] = field(
        default_factory=list,
        metadata={
            "type": "Wildcard",
            "namespace": "http://www.w3.org/2002/07/owl#",
            "process_contents": "skip",
        },
    )
    name_place_set: list[AppellationComplexType] = field(
        default_factory=list,
        metadata={
            "name": "namePlaceSet",
            "type": "Element",
            "namespace": "http://www.lido-schema.org",
        },
    )
    gml: list[PlaceComplexType.Gml] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://www.lido-schema.org",
        },
    )
    part_of_place: list[PlaceComplexType] = field(
        default_factory=list,
        metadata={
            "name": "partOfPlace",
            "type": "Element",
            "namespace": "http://www.lido-schema.org",
        },
    )
    place_classification: list[PlaceComplexType.PlaceClassification] = field(
        default_factory=list,
        metadata={
            "name": "placeClassification",
            "type": "Element",
            "namespace": "http://www.lido-schema.org",
        },
    )
    political_entity: str | None = field(
        default=None,
        metadata={
            "name": "politicalEntity",
            "type": "Attribute",
            "namespace": "http://www.lido-schema.org",
        },
    )
    geographical_entity: str | None = field(
        default=None,
        metadata={
            "name": "geographicalEntity",
            "type": "Attribute",
            "namespace": "http://www.lido-schema.org",
        },
    )

    @dataclass(kw_only=True)
    class Gml(GmlComplexType):
        lang: str | LangValue | None = field(
            default=None,
            metadata={
                "type": "Attribute",
                "namespace": "http://www.w3.org/XML/1998/namespace",
            },
        )

    @dataclass(kw_only=True)
    class PlaceClassification(ConceptComplexType):
        """
        :ivar type_value: An attribute designating a type of place by a
            given context, such as the geological or ecological aspect
            in a field collection. Examples may be stratigraphic unit or
            habitat type.

            Note that this type attribute is primarily intended for use
            in application profiles.

            - ab: Controlled terminology
            - ab: To be determined by application profiles.
        """

        type_value: str | None = field(
            default=None,
            metadata={
                "name": "type",
                "type": "Attribute",
                "namespace": "http://www.lido-schema.org",
            },
        )
