from ooxml.models.ct_array import Variant
from ooxml.models.ct_array import Vector
from ooxml.models.ct_vector_lpstr import CtVectorLpstr
from ooxml.models.ct_vector_variant import CtVectorVariant
from ooxml.models.i4 import I4
from ooxml.models.lpstr import Lpstr
from ooxml.models.properties_2 import Properties2
from ooxml.models.st_vector_base_type import StVectorBaseType


obj = Properties2(
    template='',
    company='Technology Partners International',
    words=30,
    presentation_format='On-screen Show (4:3)',
    paragraphs=6,
    slides=3,
    notes=0,
    total_time=3,
    hidden_slides=0,
    mmclips=0,
    scale_crop=False,
    heading_pairs=CtVectorVariant(
        vector=Vector(
            choice=[
                Variant(
                    choice=Lpstr(
                        value='Theme'
                    )
                ),
                Variant(
                    choice=I4(
                        value=1
                    )
                ),
                Variant(
                    choice=Lpstr(
                        value='Slide Titles'
                    )
                ),
                Variant(
                    choice=I4(
                        value=3
                    )
                ),
            ],
            base_type=StVectorBaseType.VARIANT,
            size=4
        )
    ),
    titles_of_parts=CtVectorLpstr(
        vector=Vector(
            choice=[
                Lpstr(
                    value='Office Theme'
                ),
                Lpstr(
                    value='Test Template'
                ),
                Lpstr(
                    value='First Page'
                ),
                Lpstr(
                    value='Slide based on custom layout'
                ),
            ],
            base_type=StVectorBaseType.LPSTR,
            size=4
        )
    ),
    links_up_to_date=False,
    shared_doc=False,
    hyperlinks_changed=False,
    application='Microsoft Office PowerPoint',
    app_version='14.0000'
)
