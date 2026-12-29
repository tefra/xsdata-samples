from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDate

from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.cm_update_type import (
    CmUpdateType,
)

__NAMESPACE__ = "http://www.crossref.org/schema/5.5.0"


@dataclass(kw_only=True)
class Update:
    """
    The DOI of the content being updated (e.g. corrected, retracted, etc.)
    In the CrossMark Terms and Conditions "updates" are defined as changes
    that are likely to "change the reader’s interpretation or crediting of
    the work." That is, *editorially significant* changes. "Updates" should
    not include minor changes to spelling, punctuation, formatting, etc.

    Attributes:
        value:
        type_value: This attribute should be used to list the update
            type. Allowed update types are:

            - addendum
            - clarification
            - correction
            - corrigendum
            - erratum
            - expression_of_concern
            - new_edition
            - new_version
            - partial_retraction
            - removal
            - retraction
            - withdrawal
        date: The date of the update will be displayed in the CrossMark
            dialog and can help the researcher easily tell whether they
            are likely to have seen the update.
    """

    class Meta:
        name = "update"
        namespace = "http://www.crossref.org/schema/5.5.0"

    value: str = field(
        metadata={
            "min_length": 6,
            "max_length": 2048,
            "pattern": r"^(?:10\.[0-9]{4,9}/.{1,200})$",
        }
    )
    type_value: CmUpdateType = field(
        metadata={
            "name": "type",
            "type": "Attribute",
        }
    )
    date: XmlDate = field(
        metadata={
            "type": "Attribute",
        }
    )
