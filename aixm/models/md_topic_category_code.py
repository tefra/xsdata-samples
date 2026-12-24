from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.md_topic_category_code_type import MdTopicCategoryCodeType

__NAMESPACE__ = "http://www.isotc211.org/2005/gmd"


@dataclass(kw_only=True)
class MdTopicCategoryCode:
    class Meta:
        name = "MD_TopicCategoryCode"
        namespace = "http://www.isotc211.org/2005/gmd"

    value: MdTopicCategoryCodeType = field()
