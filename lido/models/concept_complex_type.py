from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from lido.models.concept_mixed_complex_type import ConceptMixedComplexType
from lido.models.identifier_complex_type import IdentifierComplexType
from lido.models.term_complex_type import TermComplexType

__NAMESPACE__ = "http://www.lido-schema.org"


@dataclass(kw_only=True)
class ConceptComplexType(ConceptMixedComplexType):
    """
    Defines identifiers and terms for a generic concept.

    A concept is an abstract entity existing in the mind as a unit of
    thought, expressed by one or more terms.

    :ivar content:
    :ivar w3_org_2004_02_skos_core_element:
    :ivar concept_id: An identifier for the concept.

        Repeatable for identifiers from different controlled
        vocabularies or other sources.

        The recommended method, however, is to reference equivalent
        resources using a <ns0:ref
        xmlns:ns0="http://www.tei-c.org/ns/1.0"
        target="https://www.w3.org/TR/skos-reference/#mapping">
        skos:mappingRelation</ns0:ref> property, stating that two or
        more URIs refer to a similar concept, suitable for search
        expansion in information retrieval.

        Concept Identifier
    :ivar term:

        - ab: A text element for a designation, word or phrase,
          representing the generic concept used for indexing. The term
          may be obtained from a published vocabulary, preferably Linked
          Open Data, or added as a local search term for retrieval
          purposes.
        - ab: Term
        - ab: Free text
    """

    class Meta:
        name = "conceptComplexType"

    content: Any = field(
        init=False,
        default=None,
        metadata={
            "type": "Ignore",
        },
    )
    w3_org_2004_02_skos_core_element: object | None = field(
        default=None,
        metadata={
            "type": "Wildcard",
            "namespace": "http://www.w3.org/2004/02/skos/core#",
            "process_contents": "skip",
        },
    )
    concept_id: list[IdentifierComplexType] = field(
        default_factory=list,
        metadata={
            "name": "conceptID",
            "type": "Element",
            "namespace": "http://www.lido-schema.org",
        },
    )
    term: list[TermComplexType] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://www.lido-schema.org",
        },
    )
