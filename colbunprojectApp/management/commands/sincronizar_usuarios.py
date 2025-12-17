from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from colbunprojectApp.models import Usuario

class Command(BaseCommand):
    help = 'Sincroniza usuarios existentes de la tabla Usuario con Django User para habilitar login'

    def handle(self, *args, **kwargs):
        usuarios = Usuario.objects.all()
        sincronizados = 0
        creados = 0
        actualizados = 0
        
        self.stdout.write(self.style.WARNING(f'\n🔄 Iniciando sincronización de {usuarios.count()} usuarios...\n'))
        
        for usuario in usuarios:
            try:
                # Intentar obtener Django User existente
                django_user, created = User.objects.get_or_create(
                    username=usuario.email,
                    defaults={
                        'email': usuario.email,
                        'first_name': usuario.nombre.split()[0] if usuario.nombre else '',
                        'last_name': ' '.join(usuario.nombre.split()[1:]) if len(usuario.nombre.split()) > 1 else '',
                        'is_staff': usuario.rol == 'ADMINISTRADOR',
                        'is_superuser': False,
                        'is_active': usuario.activo,
                        'password': usuario.password_hash  # Ya viene hasheado
                    }
                )
                
                if created:
                    creados += 1
                    rol_texto = "ADMIN" if usuario.rol == 'ADMINISTRADOR' else "PÚBLICO"
                    self.stdout.write(self.style.SUCCESS(f'  ✓ Creado: {usuario.email} ({rol_texto})'))
                else:
                    # Actualizar datos si ya existía
                    django_user.email = usuario.email
                    django_user.first_name = usuario.nombre.split()[0] if usuario.nombre else ''
                    django_user.last_name = ' '.join(usuario.nombre.split()[1:]) if len(usuario.nombre.split()) > 1 else ''
                    django_user.is_staff = usuario.rol == 'ADMINISTRADOR'
                    django_user.is_active = usuario.activo
                    django_user.password = usuario.password_hash
                    django_user.save()
                    actualizados += 1
                    self.stdout.write(self.style.WARNING(f'  ↻ Actualizado: {usuario.email}'))
                
                sincronizados += 1
                
            except Exception as e:
                self.stdout.write(self.style.ERROR(f'  ✗ Error con {usuario.email}: {str(e)}'))
        
        self.stdout.write(self.style.SUCCESS(f'\n✅ Sincronización completada:'))
        self.stdout.write(f'   • Usuarios creados: {creados}')
        self.stdout.write(f'   • Usuarios actualizados: {actualizados}')
        self.stdout.write(f'   • Total sincronizados: {sincronizados}/{usuarios.count()}')
        
        # Mostrar usuarios con acceso admin
        admins = User.objects.filter(is_staff=True)
        if admins.exists():
            self.stdout.write(self.style.SUCCESS(f'\n👤 Usuarios con acceso al panel admin ({admins.count()}):'))
            for admin in admins:
                self.stdout.write(f'   • {admin.username}')
