from ooxml.models.ct_array import Variant
from ooxml.models.ct_array import Vector
from ooxml.models.ct_vector_lpstr import CtVectorLpstr
from ooxml.models.ct_vector_variant import CtVectorVariant
from ooxml.models.i4 import I4
from ooxml.models.lpstr import Lpstr
from ooxml.models.properties_2 import Properties2
from ooxml.models.st_vector_base_type import StVectorBaseType


obj = Properties2(
    template='Normal.dotm',
    company='Microsoft',
    pages=9,
    words=1771,
    characters=10099,
    lines=84,
    paragraphs=23,
    total_time=0,
    scale_crop=False,
    heading_pairs=CtVectorVariant(
        vector=Vector(
            choice=[
                Variant(
                    choice=Lpstr(
                        value='Title'
                    )
                ),
                Variant(
                    choice=I4(
                        value=1
                    )
                ),
            ],
            base_type=StVectorBaseType.VARIANT,
            size=2
        )
    ),
    titles_of_parts=CtVectorLpstr(
        vector=Vector(
            choice=[
                Lpstr(
                    value='Word Complex Document '
                ),
            ],
            base_type=StVectorBaseType.LPSTR,
            size=1
        )
    ),
    links_up_to_date=False,
    characters_with_spaces=11847,
    shared_doc=False,
    hyperlinks_changed=False,
    application='Microsoft Office Word',
    app_version='12.0000',
    doc_security=0
)
