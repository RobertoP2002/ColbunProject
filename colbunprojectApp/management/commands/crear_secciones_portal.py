from django.core.management.base import BaseCommand
from colbunprojectApp.models import SeccionPortal

class Command(BaseCommand):
    help = 'Crea las 6 secciones del portal con valores por defecto'

    def handle(self, *args, **kwargs):
        secciones_creadas = 0
        
        # 1. HERO
        hero, created = SeccionPortal.objects.get_or_create(
            seccion='HERO',
            defaults={
                'activo': True,
                'hero_titulo': 'Centro de Visitantes',
                'hero_subtitulo': 'Parque Angostura',
                'hero_descripcion': 'Descubre la magia de la energía hidroeléctrica, el ciclo del agua y la biodiversidad en un entorno natural único.',
            }
        )
        if created:
            secciones_creadas += 1
            self.stdout.write(self.style.SUCCESS('✓ Sección HERO creada'))
        
        # 2. INFO CARDS
        info, created = SeccionPortal.objects.get_or_create(
            seccion='INFO_CARDS',
            defaults={
                'activo': True,
                'horarios_dias': 'Martes a Domingo',
                'horarios_horas': '10:00 - 17:00 hrs',
                'horarios_nota': 'Abierto fines de semana',
                'capacidad_numero': 45,
                'capacidad_texto': 'personas',
                'capacidad_nota': 'Reserva obligatoria',
                'ubicacion_region': 'Región del Biobío',
                'ubicacion_ciudad': 'Quilaco-Santa Bárbara, Chile',
                'ubicacion_mapa_url': 'https://www.google.com/maps?q=-37.727157682872836,-71.81278005642264',
            }
        )
        if created:
            secciones_creadas += 1
            self.stdout.write(self.style.SUCCESS('✓ Sección INFO_CARDS creada'))
        
        # 3. EXPERIENCIAS
        exp, created = SeccionPortal.objects.get_or_create(
            seccion='EXPERIENCIAS',
            defaults={
                'activo': True,
                'exp_titulo': '¿Qué Encontrarás en tu Visita?',
                'exp1_icono': 'bi-water',
                'exp1_titulo': 'Energía Hidroeléctrica',
                'exp1_descripcion': 'Aprende cómo generamos energía limpia y renovable',
                'exp2_icono': 'bi-tree-fill',
                'exp2_titulo': 'Biodiversidad',
                'exp2_descripcion': 'Descubre la flora y fauna del Parque Angostura',
                'exp3_icono': 'bi-award-fill',
                'exp3_titulo': 'Sustentabilidad',
                'exp3_descripcion': 'Nuestro compromiso con el medio ambiente',
                'exp4_icono': 'bi-camera-fill',
                'exp4_titulo': 'Fotografía',
                'exp4_descripcion': 'Paisajes únicos para capturar momentos especiales',
            }
        )
        if created:
            secciones_creadas += 1
            self.stdout.write(self.style.SUCCESS('✓ Sección EXPERIENCIAS creada'))
        
        # 4. NOTICIAS (solo activar/desactivar, el contenido viene de ContenidoWeb)
        noticias, created = SeccionPortal.objects.get_or_create(
            seccion='NOTICIAS',
            defaults={
                'activo': True,
            }
        )
        if created:
            secciones_creadas += 1
            self.stdout.write(self.style.SUCCESS('✓ Sección NOTICIAS creada'))
        
        # 5. CTA
        cta, created = SeccionPortal.objects.get_or_create(
            seccion='CTA',
            defaults={
                'activo': True,
                'cta_titulo': '¿Listo para una Experiencia Única?',
                'cta_descripcion': 'Únete a nosotros en un recorrido educativo e inspirador por la energía limpia y la naturaleza.',
            }
        )
        if created:
            secciones_creadas += 1
            self.stdout.write(self.style.SUCCESS('✓ Sección CTA creada'))
        
        # 6. FOOTER
        footer, created = SeccionPortal.objects.get_or_create(
            seccion='FOOTER',
            defaults={
                'activo': True,
                'footer_titulo': 'Centro de Visitantes Colbún',
                'footer_subtitulo': 'Parque Angostura - Central Hidroeléctrica',
                'footer_email': 'contacto@colbun.cl',
                'footer_telefono': '+56 12 345 6789',
                'footer_direccion': 'Quilaco-Santa Bárbara, Chile',
                'footer_copyright': '© 2024 Colbún S.A. - Todos los derechos reservados',
            }
        )
        if created:
            secciones_creadas += 1
            self.stdout.write(self.style.SUCCESS('✓ Sección FOOTER creada'))
        
        if secciones_creadas > 0:
            self.stdout.write(self.style.SUCCESS(f'\n✅ {secciones_creadas} secciones creadas exitosamente'))
        else:
            self.stdout.write(self.style.WARNING('\n○ Todas las secciones ya existen'))
