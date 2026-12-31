from mathml.models.org.w3.pkg_1998.math.math_ml import AnnotationXml
from mathml.models.org.w3.pkg_1998.math.math_ml import Math
from mathml.models.org.w3.pkg_1998.math.math_ml import Mfrac
from mathml.models.org.w3.pkg_1998.math.math_ml import Mi
from mathml.models.org.w3.pkg_1998.math.math_ml import Mn
from mathml.models.org.w3.pkg_1998.math.math_ml import SemanticsSemantics
from xsdata.formats.dataclass.models.generics import AnyElement


obj = Math(
    choice=[
        SemanticsSemantics(
            choice=Mfrac(
                choice=[
                    Mn(
                        content=[
                            '1',
                        ]
                    ),
                    Mi(
                        content=[
                            'x',
                        ]
                    ),
                ]
            ),
            annotation_or_annotation_xml=[
                AnnotationXml(
                    any_element=AnyElement(
                        qname='zzzz',
                        text=''
                    ),
                    encoding='text/xml'
                ),
            ]
        ),
    ]
)
