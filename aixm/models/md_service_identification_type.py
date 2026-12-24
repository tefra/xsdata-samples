from __future__ import annotations

from dataclasses import dataclass

from aixm.models.abstract_md_identification_type import (
    AbstractMdIdentificationType,
)

__NAMESPACE__ = "http://www.isotc211.org/2005/gmd"


@dataclass(kw_only=True)
class MdServiceIdentificationType(AbstractMdIdentificationType):
    """
    See 19119 for further info.
    """

    class Meta:
        name = "MD_ServiceIdentification_Type"
