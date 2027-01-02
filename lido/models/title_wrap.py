from __future__ import annotations

from dataclasses import dataclass, field

from lido.models.appellation_complex_type import AppellationComplexType

__NAMESPACE__ = "http://www.lido-schema.org"


@dataclass(kw_only=True)
class TitleWrap:
    """
    - ab: A wrapper for structured information about the title or name of
      an object/work.
    - ab: Title Wrapper

    :ivar title_set: A set of structured information about one or more
        titles or object names with source information.

        Repeated to record different sources for multiple appellations.

        Title Set
    """

    class Meta:
        name = "titleWrap"
        namespace = "http://www.lido-schema.org"

    title_set: list[TitleWrap.TitleSet] = field(
        default_factory=list,
        metadata={
            "name": "titleSet",
            "type": "Element",
            "min_occurs": 1,
        },
    )

    @dataclass(kw_only=True)
    class TitleSet(AppellationComplexType):
        """
        :ivar type_value: An attribute indicating the title or name
            assigned to an object/work. Examples may include descriptive
            title, original title, or repository title. If there are
            multiple titles, it is recommended to mark one of them as
            preferred, to be used by default in displays.

            Controlled

            Linked open vocabulary for <ns0:ref
            xmlns:ns0="http://www.tei-c.org/ns/1.0"
            target="../../documents/terminology-recommendation.html#titleSet_type">Type
            of Title Set</ns0:ref>
        :ivar sortorder:
        :ivar pref:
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
        pref: str | None = field(
            default=None,
            metadata={
                "type": "Attribute",
                "namespace": "http://www.lido-schema.org",
            },
        )
