from spring.models.org.springframework.schema.beans import Bean
from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.beans import Entry
from spring.models.org.springframework.schema.beans import Import
from spring.models.org.springframework.schema.beans import Map
from spring.models.org.springframework.schema.beans import Property
from spring.models.org.springframework.schema.integration import Channel
from spring.models.org.springframework.schema.integration import QueueType


obj = Beans(
    choice=[
        Bean(
            id='foo',
            choice=[
                Property(
                    name='date',
                    ref_attribute='date'
                ),
            ],
            class_value='org.springframework.integration.monitor.MBeanExporterIntegrationTests$DateFactoryBean'
        ),
        Bean(
            id='date',
            class_value='java.util.Date'
        ),
        Bean(
            id='auto',
            choice=[
                Property(
                    name='defaultDomain',
                    value_attribute='org.springframework.integration'
                ),
                Property(
                    name='server',
                    ref_attribute='mbeanServer'
                ),
            ],
            class_value='org.springframework.jmx.export.annotation.AnnotationMBeanExporter'
        ),
        Bean(
            id='exporter',
            choice=[
                Property(
                    choice=Map(
                        entry=[
                            Entry(
                                key_attribute='foo.domain.com:type=Foo,name=foo',
                                value_ref='foo'
                            ),
                        ]
                    ),
                    name='beans'
                ),
                Property(
                    name='server',
                    ref_attribute='mbeanServer'
                ),
            ],
            class_value='org.springframework.jmx.export.MBeanExporter'
        ),
        Import(
            resource='common-context.xml'
        ),
        Channel(
            id='anonymous',
            choice=QueueType(

            )
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/integration https://www.springframework.org/schema/integration/spring-integration.xsd   http://www.springframework.org/schema/beans https://www.springframework.org/schema/beans/spring-beans.xsd   http://www.springframework.org/schema/context https://www.springframework.org/schema/context/spring-context.xsd',
    }
)
