from decimal import Decimal

from django.core.management.base import BaseCommand

from services.models import Service


SEED_SERVICES = [
    {
        'title': 'Web Platform Development',
        'slug': 'web-platform-development',
        'description': 'Scalable web apps with modern architecture.',
        'details': 'We build high-performance web products with secure backends, optimized frontends, and maintainable CI/CD pipelines.',
        'icon': 'globe',
        'image_url': 'https://images.unsplash.com/photo-1518770660439-4636190af475?auto=format&fit=crop&w=1200&q=80',
        'category': 'Web',
        'price': Decimal('2999.00'),
        'status': Service.Status.ACTIVE,
    },
    {
        'title': 'AI Workflow Automation',
        'slug': 'ai-workflow-automation',
        'description': 'Automate repetitive operations with AI-driven pipelines.',
        'details': 'From retrieval-augmented assistants to document processing and classification, we design robust AI workflows for business teams.',
        'icon': 'cpu',
        'image_url': 'https://images.unsplash.com/photo-1620712943543-bcc4688e7485?auto=format&fit=crop&w=1200&q=80',
        'category': 'AI',
        'price': Decimal('4999.00'),
        'status': Service.Status.ACTIVE,
    },
    {
        'title': 'Mobile App Engineering',
        'slug': 'mobile-app-engineering',
        'description': 'Native-feel mobile products for iOS and Android.',
        'details': 'We deliver polished mobile experiences with real-time APIs, analytics integration, and release management support.',
        'icon': 'smartphone',
        'image_url': 'https://images.unsplash.com/photo-1551650975-87deedd944c3?auto=format&fit=crop&w=1200&q=80',
        'category': 'Mobile',
        'price': Decimal('3999.00'),
        'status': Service.Status.ACTIVE,
    },
    {
        'title': 'Cloud Migration Service',
        'slug': 'cloud-migration-service',
        'description': 'Migrate legacy systems to resilient cloud infrastructure.',
        'details': 'We assess your current stack, design migration plans, and deliver monitored cloud environments with security best practices.',
        'icon': 'cloud',
        'image_url': 'https://images.unsplash.com/photo-1451187580459-43490279c0fa?auto=format&fit=crop&w=1200&q=80',
        'category': 'Cloud',
        'price': Decimal('5999.00'),
        'status': Service.Status.ACTIVE,
    },
]


class Command(BaseCommand):
    help = 'Seed the database with sample service records.'

    def handle(self, *args, **options):
        created_count = 0
        for payload in SEED_SERVICES:
            _, created = Service.objects.update_or_create(
                slug=payload['slug'],
                defaults=payload,
            )
            if created:
                created_count += 1

        self.stdout.write(self.style.SUCCESS(f'Services seeded successfully. Created: {created_count}.'))
