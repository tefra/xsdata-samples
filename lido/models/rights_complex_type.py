from __future__ import annotations

from dataclasses import dataclass, field

from lido.models.concept_complex_type import ConceptComplexType
from lido.models.date_complex_type import DateComplexType
from lido.models.rights_holder_complex_type import RightsHolderComplexType
from lido.models.text_complex_type import TextComplexType

__NAMESPACE__ = "http://www.lido-schema.org"


@dataclass(kw_only=True)
class RightsComplexType:
    """
    Defines information about rights management.

    May include copyright and other intellectual property statements as
    well as license information.

    :ivar rights_type:

        - ab: An index element for rights information being recorded.
          This can refer to a generic kind of right, such as copyright
          or a related right, but also be a specific rights or license
          statement like a standardized statement on copyright, usage,
          or access rights.
        - ab: Rights Type
        - ab: Controlled terminology

        Linked open vocabulary for <ns0:ref
        xmlns:ns0="http://www.tei-c.org/ns/1.0"
        target="../../documents/terminology-recommendation.html#rightsType">Rights
        Type</ns0:ref>
    :ivar rights_date:

        - ab: A wrapper for the date on which a right is or was current.
        - ab: Rights Date
    :ivar rights_holder: A set of elements identifying the person or the
        group of persons holding the rights referenced in <ns0:ref
        xmlns:ns0="http://www.tei-c.org/ns/1.0"
        target="#rightsType">Rights Type</ns0:ref>. Often refers to
        copyright and related rights, such as the right to reproduce,
        distribute, exhibit or use the entity in focus, for example, the
        object/work, resource or metadata record.

        - ab: Rights Holder
        - ab: Controlled terminology

        Linked open authority file, for example, one of those aggregated
        in <ns0:ref xmlns:ns0="http://www.tei-c.org/ns/1.0"
        target="http://viaf.org/">VIAF</ns0:ref>
    :ivar credit_line: A text element for a formal acknowledgment or
        statement related to the object/work, resource, or record in
        focus, regarding the roles or intentions of an owner, a
        benefactor, a producer, or other involved parties. May include,
        for instance, the name of the benefactor and the kind of
        contribution, such as a bequest, gift, or loan.

        For resources of copyrighted material, it can explicitly state
        the intended attribution for a rights holder or that the
        material has been reproduced with permission.

        For metadata and/or resources, it can also comprise an
        acknowledgment of the funding agency that supported the
        digitization and indexing.

        The text in this element should be used verbatim and can be
        expected to be displayed as such to support legal requirements
        for attribution.

        Note that legal information, such as URIs for license
        statements, should be recorded in the respective element
        <ns0:ref xmlns:ns0="http://www.tei-c.org/ns/1.0"
        target="#rightsType">Rights Type</ns0:ref>.

        - ab: Credit Line
        - ab: Free text
    """

    class Meta:
        name = "rightsComplexType"

    rights_type: list[RightsComplexType.RightsType] = field(
        default_factory=list,
        metadata={
            "name": "rightsType",
            "type": "Element",
            "namespace": "http://www.lido-schema.org",
        },
    )
    rights_date: DateComplexType | None = field(
        default=None,
        metadata={
            "name": "rightsDate",
            "type": "Element",
            "namespace": "http://www.lido-schema.org",
        },
    )
    rights_holder: list[RightsHolderComplexType] = field(
        default_factory=list,
        metadata={
            "name": "rightsHolder",
            "type": "Element",
            "namespace": "http://www.lido-schema.org",
        },
    )
    credit_line: list[TextComplexType] = field(
        default_factory=list,
        metadata={
            "name": "creditLine",
            "type": "Element",
            "namespace": "http://www.lido-schema.org",
        },
    )

    @dataclass(kw_only=True)
    class RightsType(ConceptComplexType):
        """
        :ivar type_value: An attribute for the kind of rights type,
            whether it refers to a generic kind of right, like copyright
            or performance rights, or is a specific rights or license
            statement, namely <ns0:ref
            xmlns:ns0="http://www.tei-c.org/ns/1.0"
            target="https://creativecommons.org/about/cclicenses/">Creative
            Commons Licenses</ns0:ref> and <ns0:ref
            xmlns:ns0="http://www.tei-c.org/ns/1.0"
            target="https://rightsstatements.org/">Rights
            Statements</ns0:ref>.

            Controlled terminology

            LIDO Terminology for <ns0:ref
            xmlns:ns0="http://www.tei-c.org/ns/1.0"
            target="../../documents/terminology-recommendation.html#rightsType_type">Type
            of Rights Type</ns0:ref>
        """

        type_value: str | None = field(
            default=None,
            metadata={
                "name": "type",
                "type": "Attribute",
                "namespace": "http://www.lido-schema.org",
            },
        )
