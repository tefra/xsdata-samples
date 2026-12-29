from ooxml.models.ct_array import Variant
from ooxml.models.ct_array import Vector
from ooxml.models.ct_vector_lpstr import CtVectorLpstr
from ooxml.models.ct_vector_variant import CtVectorVariant
from ooxml.models.i4 import I4
from ooxml.models.lpstr import Lpstr
from ooxml.models.properties_2 import Properties2
from ooxml.models.st_vector_base_type import StVectorBaseType


obj = Properties2(
    template='C:\\Program Files\\Microsoft Office\\Templates\\Presentation Designs\\Dad`s Tie.pot',
    company='Microsoft',
    words=400,
    presentation_format='On-screen Show (4:3)',
    paragraphs=133,
    slides=11,
    notes=4,
    total_time=55,
    hidden_slides=0,
    mmclips=0,
    scale_crop=False,
    heading_pairs=CtVectorVariant(
        vector=Vector(
            choice=[
                Variant(
                    choice=Lpstr(
                        value='Fonts Used'
                    )
                ),
                Variant(
                    choice=I4(
                        value=7
                    )
                ),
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
                        value='Embedded OLE Servers'
                    )
                ),
                Variant(
                    choice=I4(
                        value=6
                    )
                ),
                Variant(
                    choice=Lpstr(
                        value='Slide Titles'
                    )
                ),
                Variant(
                    choice=I4(
                        value=11
                    )
                ),
            ],
            base_type=StVectorBaseType.VARIANT,
            size=8
        )
    ),
    titles_of_parts=CtVectorLpstr(
        vector=Vector(
            choice=[
                Lpstr(
                    value='Times New Roman'
                ),
                Lpstr(
                    value='Arial'
                ),
                Lpstr(
                    value='Wingdings'
                ),
                Lpstr(
                    value='Century'
                ),
                Lpstr(
                    value='Verdana'
                ),
                Lpstr(
                    value='Georgia'
                ),
                Lpstr(
                    value='Tahoma'
                ),
                Lpstr(
                    value='Dad`s Tie'
                ),
                Lpstr(
                    value='Microsoft Graph 2000 Chart'
                ),
                Lpstr(
                    value='WordPad Document'
                ),
                Lpstr(
                    value='Image Document'
                ),
                Lpstr(
                    value='Microsoft Equation 3.0'
                ),
                Lpstr(
                    value='Microsoft PowerPoint Slide'
                ),
                Lpstr(
                    value='Microsoft WordArt 3.2'
                ),
                Lpstr(
                    value='Typical Performance Presentation '
                ),
                Lpstr(
                    value='Text – different font applied to each bullet level'
                ),
                Lpstr(
                    value='Two Charts'
                ),
                Lpstr(
                    value='Inserted Objects'
                ),
                Lpstr(
                    value='Some more text related features…'
                ),
                Lpstr(
                    value='Clipart & Text Placeholder'
                ),
                Lpstr(
                    value='Slide 7'
                ),
                Lpstr(
                    value='Slide 8'
                ),
                Lpstr(
                    value='Tediously Drawn “Network” diagrams  '
                ),
                Lpstr(
                    value='Slide 10'
                ),
                Lpstr(
                    value='Slide 11'
                ),
            ],
            base_type=StVectorBaseType.LPSTR,
            size=25
        )
    ),
    links_up_to_date=False,
    shared_doc=False,
    hyperlinks_changed=False,
    application='Microsoft PowerPoint',
    app_version='12.0000'
)
