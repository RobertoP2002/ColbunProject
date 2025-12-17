from .models import Usuario

def user_role_processor(request):
    """
    Context processor que agrega el rol y tipo del usuario a todos los templates.
    Superusers y staff de Django se tratan como administradores.
    """
    user_role = None
    user_tipo = None
    
    if request.user.is_authenticated:
        # Superusers y staff siempre tienen acceso de admin
        if request.user.is_superuser or request.user.is_staff:
            user_role = 'ADMINISTRADOR'
            user_tipo = 'PERSONAL'
        else:
            try:
                usuario = Usuario.objects.get(email=request.user.email)
                user_role = usuario.rol
                user_tipo = usuario.tipo_usuario
            except Usuario.DoesNotExist:
                pass
    
    return {
        'user_role': user_role,
        'user_tipo': user_tipo,
    }
