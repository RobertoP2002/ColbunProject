from django.core.management.base import BaseCommand
from colbunprojectApp.models import ContenidoWeb
from datetime import datetime

class Command(BaseCommand):
    help = 'Crea contenidos de ejemplo para el portal público'

    def handle(self, *args, **kwargs):
        # Contenido de INICIO (Hero Section)
        inicio, created = ContenidoWeb.objects.get_or_create(
            tipo_pagina='INICIO',
            defaults={
                'titulo': 'Centro de Visitantes',
                'cuerpo_texto': 'Descubre la magia de la energía hidroeléctrica, el ciclo del agua y la biodiversidad en un entorno natural único.',
                'estado': 'PUBLICADO',
                'fecha_publicacion': datetime.now()
            }
        )
        if created:
            self.stdout.write(self.style.SUCCESS('✓ Contenido INICIO creado'))
        else:
            self.stdout.write(self.style.WARNING('○ Contenido INICIO ya existe'))

        # Contenido de HORARIOS
        horarios, created = ContenidoWeb.objects.get_or_create(
            tipo_pagina='HORARIOS',
            defaults={
                'titulo': 'Horarios de Atención',
                'cuerpo_texto': '<p class="mb-2">Martes a Domingo</p><strong>10:00 - 17:00 hrs</strong><p class="text-muted mt-2 mb-0"><small><i class="bi bi-info-circle"></i> Abierto fines de semana</small></p>',
                'estado': 'PUBLICADO',
                'fecha_publicacion': datetime.now()
            }
        )
        if created:
            self.stdout.write(self.style.SUCCESS('✓ Contenido HORARIOS creado'))
        else:
            self.stdout.write(self.style.WARNING('○ Contenido HORARIOS ya existe'))

        # Contenido de HISTORIA
        historia, created = ContenidoWeb.objects.get_or_create(
            tipo_pagina='HISTORIA',
            defaults={
                'titulo': 'Historia del Museo',
                'cuerpo_texto': 'El Centro de Visitantes Angostura es un espacio educativo dedicado a mostrar la importancia de la energía hidroeléctrica y la conservación del medio ambiente.',
                'estado': 'PUBLICADO',
                'fecha_publicacion': datetime.now()
            }
        )
        if created:
            self.stdout.write(self.style.SUCCESS('✓ Contenido HISTORIA creado'))
        else:
            self.stdout.write(self.style.WARNING('○ Contenido HISTORIA ya existe'))

        self.stdout.write(self.style.SUCCESS('\n✅ Proceso completado. Los contenidos están listos para editar desde el panel admin.'))
