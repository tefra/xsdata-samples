from __future__ import annotations

from dataclasses import dataclass

from aixm.models.abstract_md_content_information_type import (
    AbstractMdContentInformationType,
)

__NAMESPACE__ = "http://www.isotc211.org/2005/gmd"


@dataclass(kw_only=True)
class AbstractMdContentInformation(AbstractMdContentInformationType):
    class Meta:
        name = "AbstractMD_ContentInformation"
        namespace = "http://www.isotc211.org/2005/gmd"
