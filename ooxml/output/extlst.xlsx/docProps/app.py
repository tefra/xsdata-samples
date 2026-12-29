from ooxml.models.ct_array import Variant
from ooxml.models.ct_array import Vector
from ooxml.models.ct_vector_lpstr import CtVectorLpstr
from ooxml.models.ct_vector_variant import CtVectorVariant
from ooxml.models.i4 import I4
from ooxml.models.lpstr import Lpstr
from ooxml.models.properties_2 import Properties2
from ooxml.models.st_vector_base_type import StVectorBaseType


obj = Properties2(
    scale_crop=False,
    heading_pairs=CtVectorVariant(
        vector=Vector(
            choice=[
                Variant(
                    choice=Lpstr(
                        value='Worksheets'
                    )
                ),
                Variant(
                    choice=I4(
                        value=4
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
                    value='Sheet4'
                ),
                Lpstr(
                    value='Sheet1'
                ),
                Lpstr(
                    value='Sheet2'
                ),
                Lpstr(
                    value='Sheet3'
                ),
            ],
            base_type=StVectorBaseType.LPSTR,
            size=4
        )
    ),
    links_up_to_date=False,
    shared_doc=False,
    hyperlinks_changed=False,
    application='Microsoft Excel',
    app_version='14.0300',
    doc_security=0
)
