import os
import qrcode
from django.core.management.base import BaseCommand
from django.conf import settings
from quiz.models import Sector


class Command(BaseCommand):
    help = 'Generate QR codes for all sectors'

    def add_arguments(self, parser):
        parser.add_argument(
            '--output-dir',
            default='qrs',
            help='Output directory for QR codes (default: qrs)'
        )
        parser.add_argument(
            '--base-url',
            default='https://polocuest.app',
            help='Base URL for QR codes (default: https://polocuest.app)'
        )

    def handle(self, *args, **options):
        output_dir = options['output_dir']
        base_url = options['base_url']

        # Create output directory if it doesn't exist
        if not os.path.exists(output_dir):
            os.makedirs(output_dir)
            self.stdout.write(f'Created directory: {output_dir}')

        # Generate QR codes for all sectors
        sectors = Sector.objects.filter(is_active=True).order_by('order')

        if not sectors.exists():
            self.stdout.write(self.style.WARNING('No active sectors found. Run seed_data first.'))
            return

        for sector in sectors:
            # Generate QR code URL
            qr_url = f"{base_url}/s/{sector.slug}"

            # Create QR code
            qr = qrcode.QRCode(
                version=1,
                error_correction=qrcode.constants.ERROR_CORRECT_L,
                box_size=10,
                border=4,
            )
            qr.add_data(qr_url)
            qr.make(fit=True)

            # Create image
            img = qr.make_image(fill_color="black", back_color="white")

            # Save image
            filename = f"{sector.slug}.png"
            filepath = os.path.join(output_dir, filename)
            img.save(filepath)

            self.stdout.write(f'Generated QR code for {sector.name}: {filepath}')
            self.stdout.write(f'  URL: {qr_url}')

        # Generate info file
        info_file = os.path.join(output_dir, 'README.txt')
        with open(info_file, 'w', encoding='utf-8') as f:
            f.write('PoloCuest - QR Codes\n')
            f.write('====================\n\n')
            f.write('Estos códigos QR dirigen a los usuarios a los diferentes sectores del quiz.\n\n')
            f.write('URLs generadas:\n')
            for sector in sectors:
                f.write(f'- {sector.name}: {base_url}/s/{sector.slug}\n')
            f.write('\nInstrucciones de uso:\n')
            f.write('1. Imprime estos códigos QR\n')
            f.write('2. Colócalos en cada sector del Polo Científico y Tecnológico\n')
            f.write('3. Los visitantes escanean el código para acceder al quiz del sector\n')

        self.stdout.write(self.style.SUCCESS(f'Successfully generated {sectors.count()} QR codes in {output_dir}/'))