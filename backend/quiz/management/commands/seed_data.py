from django.core.management.base import BaseCommand
from quiz.models import Sector, Quiz, Question, Choice


class Command(BaseCommand):
    help = 'Seed database with sample data for PoloCuest'

    def handle(self, *args, **options):
        self.stdout.write(self.style.SUCCESS('Starting data seeding...'))

        # Create sectors
        sectors_data = [
            {
                'name': 'Biotecnología',
                'description': 'Sector dedicado a la investigación y desarrollo en biotecnología',
                'slug': 'biotecnologia',
                'order': 1,
                'image_url': 'https://polocuest.app/images/biotecnologia.jpg'
            },
            {
                'name': 'Tecnología de la Información',
                'description': 'Centro de desarrollo de software y tecnologías digitales',
                'slug': 'tecnologia-informacion',
                'order': 2,
                'image_url': 'https://polocuest.app/images/tecnologia.jpg'
            },
            {
                'name': 'Energías Renovables',
                'description': 'Investigación en energía solar, eólica y sustentable',
                'slug': 'energias-renovables',
                'order': 3,
                'image_url': 'https://polocuest.app/images/energia.jpg'
            },
            {
                'name': 'Agrotecnología',
                'description': 'Innovación en técnicas agrícolas y ganaderas',
                'slug': 'agrotecnologia',
                'order': 4,
                'image_url': 'https://polocuest.app/images/agro.jpg'
            },
            {
                'name': 'Nanotecnología',
                'description': 'Desarrollo de materiales y dispositivos a escala nanométrica',
                'slug': 'nanotecnologia',
                'order': 5,
                'image_url': 'https://polocuest.app/images/nano.jpg'
            }
        ]

        sectors = []
        for sector_data in sectors_data:
            sector, created = Sector.objects.get_or_create(
                slug=sector_data['slug'],
                defaults=sector_data
            )
            sectors.append(sector)
            if created:
                self.stdout.write(f'Created sector: {sector.name}')
            else:
                self.stdout.write(f'Sector already exists: {sector.name}')

        # Create quizzes and questions
        quiz_data = [
            {
                'sector': sectors[0],  # Biotecnología
                'title': 'Conocimientos Básicos de Biotecnología',
                'time_limit_seconds': 300,
                'questions': [
                    {
                        'text': '¿Qué es la biotecnología?',
                        'type': 'single',
                        'choices': [
                            ('El uso de organismos vivos para crear productos útiles', True),
                            ('El estudio de la vida en general', False),
                            ('La creación de robots biológicos', False),
                            ('El análisis de ADN únicamente', False)
                        ]
                    },
                    {
                        'text': '¿Cuáles son aplicaciones de la biotecnología?',
                        'type': 'multiple',
                        'choices': [
                            ('Producción de medicamentos', True),
                            ('Agricultura mejorada', True),
                            ('Viajes espaciales', False),
                            ('Tratamiento de aguas residuales', True)
                        ]
                    },
                    {
                        'text': '¿Qué significa ADN?',
                        'type': 'single',
                        'choices': [
                            ('Ácido Desoxirribonucleico', True),
                            ('Análisis de Datos Nucleares', False),
                            ('Actividad de Neuronas', False),
                            ('Asociación de Núcleos', False)
                        ]
                    },
                    {
                        'text': '¿Cuáles son herramientas importantes en biotecnología?',
                        'type': 'multiple',
                        'choices': [
                            ('PCR (Reacción en Cadena de la Polimerasa)', True),
                            ('Microscopios electrónicos', True),
                            ('Martillos', False),
                            ('Cultivos celulares', True)
                        ]
                    },
                    {
                        'text': '¿Qué es la ingeniería genética?',
                        'type': 'single',
                        'choices': [
                            ('Modificación directa del material genético', True),
                            ('Construcción de edificios con genes', False),
                            ('Reparación de máquinas biológicas', False),
                            ('Estudio de la herencia únicamente', False)
                        ]
                    }
                ]
            },
            {
                'sector': sectors[1],  # TI
                'title': 'Fundamentos de Tecnología de la Información',
                'time_limit_seconds': 240,
                'questions': [
                    {
                        'text': '¿Qué significa CPU en computación?',
                        'type': 'single',
                        'choices': [
                            ('Unidad Central de Procesamiento', True),
                            ('Control de Programas Unidos', False),
                            ('Centro de Procesos Únicos', False),
                            ('Computadora Personal Universal', False)
                        ]
                    },
                    {
                        'text': '¿Cuáles son lenguajes de programación populares?',
                        'type': 'multiple',
                        'choices': [
                            ('Python', True),
                            ('JavaScript', True),
                            ('HTML', False),
                            ('Java', True)
                        ]
                    },
                    {
                        'text': '¿Qué es el cloud computing?',
                        'type': 'single',
                        'choices': [
                            ('Servicios de computación a través de internet', True),
                            ('Computación en las nubes literales', False),
                            ('Programación de clima', False),
                            ('Almacenamiento en el cielo', False)
                        ]
                    },
                    {
                        'text': '¿Cuáles son componentes básicos de una red?',
                        'type': 'multiple',
                        'choices': [
                            ('Router', True),
                            ('Switch', True),
                            ('Teclado', False),
                            ('Firewall', True)
                        ]
                    },
                    {
                        'text': '¿Qué es una base de datos?',
                        'type': 'single',
                        'choices': [
                            ('Sistema organizado para almacenar y gestionar información', True),
                            ('Base física donde se apoyan las computadoras', False),
                            ('Conjunto de datos desordenados', False),
                            ('Programa para navegar en internet', False)
                        ]
                    }
                ]
            },
            {
                'sector': sectors[2],  # Energías Renovables
                'title': 'Energías Renovables y Sustentabilidad',
                'time_limit_seconds': 270,
                'questions': [
                    {
                        'text': '¿Cuáles son fuentes de energía renovable?',
                        'type': 'multiple',
                        'choices': [
                            ('Solar', True),
                            ('Eólica', True),
                            ('Carbón', False),
                            ('Hidroeléctrica', True)
                        ]
                    },
                    {
                        'text': '¿Qué es la energía fotovoltaica?',
                        'type': 'single',
                        'choices': [
                            ('Conversión directa de luz solar en electricidad', True),
                            ('Energía que produce fotos', False),
                            ('Electricidad que emite luz', False),
                            ('Energía de las plantas', False)
                        ]
                    },
                    {
                        'text': '¿Cuáles son ventajas de las energías renovables?',
                        'type': 'multiple',
                        'choices': [
                            ('Son inagotables', True),
                            ('No contaminan', True),
                            ('Son muy baratas inicialmente', False),
                            ('Reducen la dependencia de combustibles fósiles', True)
                        ]
                    },
                    {
                        'text': '¿Qué es la biomasa como fuente energética?',
                        'type': 'single',
                        'choices': [
                            ('Materia orgánica usada como combustible', True),
                            ('Masa de bacterias', False),
                            ('Peso de los seres vivos', False),
                            ('Energía de los músculos', False)
                        ]
                    },
                    {
                        'text': '¿Cómo funciona un aerogenerador?',
                        'type': 'single',
                        'choices': [
                            ('Convierte energía cinética del viento en electricidad', True),
                            ('Genera viento artificialmente', False),
                            ('Purifica el aire', False),
                            ('Mide la velocidad del viento', False)
                        ]
                    }
                ]
            },
            {
                'sector': sectors[3],  # Agrotecnología
                'title': 'Innovación en Agrotecnología',
                'time_limit_seconds': 300,
                'questions': [
                    {
                        'text': '¿Qué es la agricultura de precisión?',
                        'type': 'single',
                        'choices': [
                            ('Gestión optimizada de cultivos usando tecnología', True),
                            ('Agricultura muy cuidadosa manualmente', False),
                            ('Cultivos en espacios muy pequeños', False),
                            ('Agricultura con herramientas precisas únicamente', False)
                        ]
                    },
                    {
                        'text': '¿Cuáles tecnologías se usan en agrotecnología moderna?',
                        'type': 'multiple',
                        'choices': [
                            ('Drones', True),
                            ('GPS', True),
                            ('Teléfonos antiguos', False),
                            ('Sensores IoT', True)
                        ]
                    },
                    {
                        'text': '¿Qué son los cultivos hidropónicos?',
                        'type': 'single',
                        'choices': [
                            ('Cultivos sin suelo, usando soluciones nutritivas', True),
                            ('Cultivos que necesitan mucha agua', False),
                            ('Cultivos submarinos', False),
                            ('Cultivos en el agua de lluvia', False)
                        ]
                    },
                    {
                        'text': '¿Cuáles son beneficios de la agrotecnología?',
                        'type': 'multiple',
                        'choices': [
                            ('Mayor eficiencia en el uso de recursos', True),
                            ('Mejor rendimiento de cultivos', True),
                            ('Eliminación total del trabajo humano', False),
                            ('Reducción del impacto ambiental', True)
                        ]
                    },
                    {
                        'text': '¿Qué son los organismos genéticamente modificados (OGM)?',
                        'type': 'single',
                        'choices': [
                            ('Organismos cuyo ADN ha sido alterado artificialmente', True),
                            ('Organismos muy grandes', False),
                            ('Organismos que modifican su entorno', False),
                            ('Organismos perfectos', False)
                        ]
                    }
                ]
            },
            {
                'sector': sectors[4],  # Nanotecnología
                'title': 'Conceptos de Nanotecnología',
                'time_limit_seconds': 240,
                'questions': [
                    {
                        'text': '¿Qué tamaño tienen las nanopartículas?',
                        'type': 'single',
                        'choices': [
                            ('Entre 1 y 100 nanómetros', True),
                            ('1 metro', False),
                            ('1 milímetro', False),
                            ('1 centímetro', False)
                        ]
                    },
                    {
                        'text': '¿En qué campos se aplica la nanotecnología?',
                        'type': 'multiple',
                        'choices': [
                            ('Medicina', True),
                            ('Electrónica', True),
                            ('Cocina tradicional', False),
                            ('Materiales', True)
                        ]
                    },
                    {
                        'text': '¿Qué es un nanómetro?',
                        'type': 'single',
                        'choices': [
                            ('Una billonésima parte de un metro', True),
                            ('Una millonésima parte de un metro', False),
                            ('Una milésima parte de un metro', False),
                            ('Un metro muy pequeño', False)
                        ]
                    },
                    {
                        'text': '¿Cuáles son aplicaciones médicas de la nanotecnología?',
                        'type': 'multiple',
                        'choices': [
                            ('Administración dirigida de medicamentos', True),
                            ('Diagnóstico temprano', True),
                            ('Cirugía tradicional', False),
                            ('Implantes mejorados', True)
                        ]
                    },
                    {
                        'text': '¿Qué son los nanotubos de carbono?',
                        'type': 'single',
                        'choices': [
                            ('Estructuras cilíndricas de átomos de carbono', True),
                            ('Tubos muy pequeños de cualquier material', False),
                            ('Tubos que contienen carbón', False),
                            ('Estructuras esféricas de carbono', False)
                        ]
                    }
                ]
            }
        ]

        for quiz_info in quiz_data:
            quiz, created = Quiz.objects.get_or_create(
                sector=quiz_info['sector'],
                title=quiz_info['title'],
                defaults={
                    'time_limit_seconds': quiz_info['time_limit_seconds']
                }
            )

            if created:
                self.stdout.write(f'Created quiz: {quiz.title}')

                for order, question_info in enumerate(quiz_info['questions'], 1):
                    question = Question.objects.create(
                        quiz=quiz,
                        text=question_info['text'],
                        type=question_info['type'],
                        order=order
                    )

                    for choice_order, (choice_text, is_correct) in enumerate(question_info['choices'], 1):
                        Choice.objects.create(
                            question=question,
                            text=choice_text,
                            is_correct=is_correct,
                            order=choice_order
                        )

                    self.stdout.write(f'  Added question: {question.text[:50]}...')
            else:
                self.stdout.write(f'Quiz already exists: {quiz.title}')

        self.stdout.write(self.style.SUCCESS('Data seeding completed successfully!'))