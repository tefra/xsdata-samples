from mathml.models.org.w3.pkg_1998.math.math_ml import Math
from mathml.models.org.w3.pkg_1998.math.math_ml import Mi


obj = Math(
    choice=[
        Math.Semantics(
            choice=Mi(
                content=[
                    'x',
                ]
            ),
            definition_url='http://example.com'
        ),
    ]
)
