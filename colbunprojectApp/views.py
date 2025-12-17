from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.core.files.storage import FileSystemStorage
from .forms import (
    UsuarioForm, ReservaForm, ReservaAprobacionForm, VisitanteForm,
    CalificacionForm, CalificacionModeracionForm, ContenidoWebForm,
    MultimediaForm, EstadisticaForm, ReservaFiltroForm, ContenidoFiltroForm
)
from .models import Usuario, Reserva, Visitante, Calificacion, ContenidoWeb, Multimedia, Estadistica, NotificacionEmail, SeccionPortal
from django.http import HttpResponse, Http404
import xlwt
from django.core.paginator import Paginator
from django.contrib.auth.decorators import login_required, permission_required
from django.views.decorators.cache import never_cache
from django.views.decorators.http import require_http_methods, require_POST
from datetime import datetime
from django.core.mail import send_mail
from django.conf import settings
from django.db.models import Max

# ================= DECORADORES PERSONALIZADOS =================
def admin_required(view_func):
    """
    Decorador que verifica si el usuario tiene rol administrativo.
    Permite acceso a:
    - Django superusers (is_superuser=True)
    - Django staff (is_staff=True)
    - Usuarios con rol: ADMINISTRADOR
    """
    from functools import wraps
    
    @wraps(view_func)
    def wrapper(request, *args, **kwargs):
        if not request.user.is_authenticated:
            return redirect('/accounts/login/')
        
        # Permitir acceso a superusers y staff de Django
        if request.user.is_superuser or request.user.is_staff:
            return view_func(request, *args, **kwargs)
        
        # Verificar rol en tabla personalizada
        try:
            usuario = Usuario.objects.get(email=request.user.email)
            # Verificar que NO sea usuario público
            if usuario.rol == 'PUBLICO' or usuario.tipo_usuario == 'VISITANTE':
                messages.error(request, 'No tienes permisos para acceder a esta sección.')
                return redirect('portal')
        except Usuario.DoesNotExist:
            messages.error(request, 'No tienes permisos para acceder a esta sección.')
            return redirect('portal')
        
        return view_func(request, *args, **kwargs)
    
    return wrapper

# ================= FUNCIONES AUXILIARES =================
def enviar_correo_aprobacion(reserva, usuario_aprobador=None):
    """
    Envía correo de aprobación al coordinador y registra la notificación.

    Args:
        reserva: Instancia de Reserva aprobada
        usuario_aprobador: Usuario que aprobó (opcional)

    Returns:
        bool: True si se envió exitosamente, False en caso contrario
    """
    try:
        # Asegurar que todos los strings estén en UTF-8
        asunto = 'Solicitud de Visita Aprobada - {}'.format(reserva.codigo_reserva)

        observaciones_texto = ''
        if reserva.observaciones:
            observaciones_texto = 'Observaciones: {}\n\n'.format(reserva.observaciones)

        mensaje = """Estimado/a {},

Su solicitud de visita al Centro de Visitantes Angostura ha sido APROBADA exitosamente.

=== RESUMEN DE LA VISITA ===

Codigo de Reserva: {}
Institucion: {}
Tipo de Grupo: {}
Fecha de Visita: {}
Hora de Inicio: {}
Numero de Visitantes: {}

Coordinador: {}
Email de contacto: {}

{}=== INSTRUCCIONES ===

Por favor, llegue 15 minutos antes de la hora programada.
Recuerde traer su documento de identidad.
El numero maximo de visitantes debe ser respetado.

Si necesita realizar algun cambio o tiene consultas, no dude en contactarnos.

Saludos cordiales,
Centro de Visitantes Angostura""".format(
            reserva.nombre_coordinador,
            reserva.codigo_reserva,
            reserva.nombre_institucion,
            reserva.get_tipo_grupo_display(),
            reserva.fecha_visita.strftime('%d/%m/%Y'),
            reserva.hora_inicio.strftime('%H:%M'),
            reserva.numero_visitantes,
            reserva.nombre_coordinador,
            reserva.email_coordinador,
            observaciones_texto
        )

        # Usar send_mail simple con los parámetros correctos
        from django.core.mail import send_mail

        send_mail(
            subject=asunto,
            message=mensaje,
            from_email=settings.EMAIL_HOST_USER,
            recipient_list=[reserva.email_coordinador],
            fail_silently=False,
        )

        # Registrar la notificación en la base de datos
        NotificacionEmail.objects.create(
            id_reserva=reserva,
            id_usuario_generador=usuario_aprobador,
            tipo_notificacion='APROBACION',
            destinatario_email=reserva.email_coordinador,
            asunto=asunto,
            estado_envio='ENVIADO'
        )

        return True
    except Exception as e:
        # Registrar el fallo en la base de datos
        try:
            NotificacionEmail.objects.create(
                id_reserva=reserva,
                id_usuario_generador=usuario_aprobador,
                tipo_notificacion='APROBACION',
                destinatario_email=reserva.email_coordinador,
                asunto=asunto if 'asunto' in locals() else 'Error al generar asunto',
                estado_envio='FALLIDO'
            )
        except:
            pass

        print(f"Error al enviar correo de aprobacion: {str(e)}")
        import traceback
        traceback.print_exc()
        return False

def enviar_correo_rechazo(reserva, usuario_rechazador=None):
    """
    Envía correo de rechazo al coordinador y registra la notificación.

    Args:
        reserva: Instancia de Reserva rechazada
        usuario_rechazador: Usuario que rechazó (opcional)

    Returns:
        bool: True si se envió exitosamente, False en caso contrario
    """
    try:
        # Asegurar que todos los strings estén en UTF-8
        asunto = 'Solicitud de Visita Rechazada - {}'.format(reserva.codigo_reserva)

        motivo_texto = ''
        if reserva.motivo_rechazo:
            motivo_texto = 'Motivo del rechazo: {}\\n\\n'.format(reserva.motivo_rechazo)

        mensaje = """Estimado/a {},

Lamentamos informarle que su solicitud de visita al Centro de Visitantes Angostura ha sido RECHAZADA.

=== DETALLES DE LA SOLICITUD ===

Codigo de Reserva: {}
Institucion: {}
Tipo de Grupo: {}
Fecha de Visita Solicitada: {}
Hora de Inicio: {}
Numero de Visitantes: {}

Coordinador: {}
Email de contacto: {}

{}=== PROXIMOS PASOS ===

Si desea realizar una nueva solicitud o tiene consultas sobre este rechazo, 
no dude en contactarnos o enviar una nueva solicitud de visita.

Puede realizar una nueva reserva ingresando a nuestro portal web.

Saludos cordiales,
Centro de Visitantes Angostura""".format(
            reserva.nombre_coordinador,
            reserva.codigo_reserva,
            reserva.nombre_institucion,
            reserva.get_tipo_grupo_display(),
            reserva.fecha_visita.strftime('%d/%m/%Y'),
            reserva.hora_inicio.strftime('%H:%M'),
            reserva.numero_visitantes,
            reserva.nombre_coordinador,
            reserva.email_coordinador,
            motivo_texto
        )

        # Usar send_mail simple con los parámetros correctos
        from django.core.mail import send_mail

        send_mail(
            subject=asunto,
            message=mensaje,
            from_email=settings.EMAIL_HOST_USER,
            recipient_list=[reserva.email_coordinador],
            fail_silently=False,
        )

        # Registrar la notificación en la base de datos
        NotificacionEmail.objects.create(
            id_reserva=reserva,
            id_usuario_generador=usuario_rechazador,
            tipo_notificacion='RECHAZO',
            destinatario_email=reserva.email_coordinador,
            asunto=asunto,
            estado_envio='ENVIADO'
        )

        return True
    except Exception as e:
        # Registrar el fallo en la base de datos
        try:
            NotificacionEmail.objects.create(
                id_reserva=reserva,
                id_usuario_generador=usuario_rechazador,
                tipo_notificacion='RECHAZO',
                destinatario_email=reserva.email_coordinador,
                asunto=asunto if 'asunto' in locals() else 'Error al generar asunto',
                estado_envio='FALLIDO'
            )
        except:
            pass

        print(f"Error al enviar correo de rechazo: {str(e)}")
        import traceback
        traceback.print_exc()
        return False

# ================= INICIO Y PORTAL PÚBLICO =================
@never_cache
@login_required(login_url='/accounts/login/')
def inicio(request):
    """
    Redirige a los usuarios según su rol:
    - Superusers y staff de Django -> Panel admin
    - Usuarios PUBLICO/VISITANTE -> Portal público
    - Usuarios ADMINISTRADOR -> Panel admin
    """
    # Superusers y staff siempre van al panel admin
    if request.user.is_superuser or request.user.is_staff:
        return render(request, 'index.html')
    
    try:
        # Intentar obtener el usuario de nuestra tabla personalizada
        usuario = Usuario.objects.get(email=request.user.email)
        
        # Si es usuario público, redirigir al portal
        if usuario.rol == 'PUBLICO' or usuario.tipo_usuario == 'VISITANTE':
            return redirect('portal')
        else:
            # Administradores y otros roles van al panel admin
            return render(request, 'index.html')
    except Usuario.DoesNotExist:
        # Si no existe en nuestra tabla, redirigir al portal por seguridad
        return redirect('portal')

def portal(request):
    # Cargar contenidos de noticias
    contenidos = ContenidoWeb.objects.filter(estado='PUBLICADO', tipo_pagina='NOTICIAS').order_by('-fecha_publicacion')[:3]
    
    # Cargar las 6 secciones del portal
    secciones = {}
    for seccion_tipo in ['HERO', 'INFO_CARDS', 'EXPERIENCIAS', 'NOTICIAS', 'CTA', 'FOOTER']:
        try:
            secciones[seccion_tipo] = SeccionPortal.objects.get(seccion=seccion_tipo)
        except SeccionPortal.DoesNotExist:
            secciones[seccion_tipo] = None
    
    data = {
        'contenidos': contenidos,
        'hero': secciones['HERO'],
        'info': secciones['INFO_CARDS'],
        'experiencias': secciones['EXPERIENCIAS'],
        'noticias_seccion': secciones['NOTICIAS'],
        'cta': secciones['CTA'],
        'footer_seccion': secciones['FOOTER'],
    }
    return render(request, 'portal/inicio.html', data)

def galeria(request):
    # Mostrar solo imágenes de la galería pública (sin asociación a contenido)
    imagenes = Multimedia.objects.filter(tipo='IMAGEN', id_contenido__isnull=True).order_by('-fecha_subida')
    data = {'imagenes': imagenes}
    return render(request, 'portal/galeria.html', data)

def testimonios(request):
    calificaciones = Calificacion.objects.filter(publicado=True).order_by('-fecha_calificacion')
    data = {'calificaciones': calificaciones}
    return render(request, 'portal/testimonios.html', data)

@require_http_methods(["GET", "POST"])
def registroPublico(request):
    """
    Registro público para usuarios visitantes.
    Crea un Usuario en la base de datos y un User de Django para autenticación.
    """
    from django.contrib.auth.models import User
    from django.contrib.auth import login
    from .forms import RegistroPublicoForm
    
    if request.method == 'POST':
        form = RegistroPublicoForm(request.POST)
        
        if form.is_valid():
            # Verificar si ya existe un usuario de Django con este email
            if User.objects.filter(username=form.cleaned_data['email']).exists():
                messages.error(request, 'Ya existe una cuenta con este correo electrónico. Por favor inicia sesión o usa otro correo.')
                data = {
                    'form': form,
                    'titulo': 'Crear Cuenta'
                }
                return render(request, 'registration/registro.html', data)
            
            # Crear el usuario en nuestra tabla personalizada
            usuario = form.save(commit=False)
            usuario.tipo_usuario = 'VISITANTE'
            usuario.rol = 'PUBLICO'
            usuario.requiere_login = True
            usuario.activo = True
            usuario.password_hash = form.cleaned_data['password']  # Se hasheará automáticamente en el modelo
            usuario.save()
            
            # Crear usuario de Django para autenticación
            django_user = User.objects.create_user(
                username=usuario.email,
                email=usuario.email,
                password=form.cleaned_data['password'],
                first_name=usuario.nombre.split()[0] if usuario.nombre else '',
                last_name=' '.join(usuario.nombre.split()[1:]) if len(usuario.nombre.split()) > 1 else ''
            )
            
            # Iniciar sesión automáticamente con backend explícito
            from django.contrib.auth import authenticate
            authenticated_user = authenticate(request, username=usuario.email, password=form.cleaned_data['password'])
            if authenticated_user:
                login(request, authenticated_user, backend='django.contrib.auth.backends.ModelBackend')
            
            messages.success(request, f'¡Bienvenido {usuario.nombre}! Tu cuenta ha sido creada exitosamente.')
            return redirect('portal')
    else:
        form = RegistroPublicoForm()
    
    data = {
        'form': form,
        'titulo': 'Crear Cuenta'
    }
    return render(request, 'registration/registro.html', data)

# ================= USUARIOS =================
@login_required(login_url='/accounts/login/')
@never_cache
@admin_required
@permission_required('colbunprojectApp.view_usuario', login_url='/accounts/login/')
def usuarios(request):
    usuarios = Usuario.objects.all()
    data = {'titulo': 'Gestión de Usuarios', 'usuarios': usuarios}
    return render(request, 'usuarios/usuarios.html', data)

@login_required(login_url='/accounts/login/')
@never_cache
@permission_required('colbunprojectApp.add_usuario', login_url='/accounts/login/')
def crearUsuario(request):
    from django.contrib.auth.models import User
    
    form = UsuarioForm()
    data = {
        'titulo': 'Crear Usuario',
        'form': form,
        'ruta': '/colbun/usuarios/'
    }
    if request.method == 'POST':
        form = UsuarioForm(request.POST)
        if form.is_valid():
            # Guardar Usuario personalizado
            usuario = form.save()
            
            # Crear Django User para autenticación
            django_user, created = User.objects.get_or_create(
                username=usuario.email,
                defaults={
                    'email': usuario.email,
                    'first_name': usuario.nombre.split()[0] if usuario.nombre else '',
                    'last_name': ' '.join(usuario.nombre.split()[1:]) if len(usuario.nombre.split()) > 1 else '',
                    'is_staff': usuario.rol == 'ADMINISTRADOR',  # Acceso al panel admin si es ADMINISTRADOR
                    'is_active': usuario.activo
                }
            )
            
            # Si ya existía, actualizar datos
            if not created:
                django_user.email = usuario.email
                django_user.first_name = usuario.nombre.split()[0] if usuario.nombre else ''
                django_user.last_name = ' '.join(usuario.nombre.split()[1:]) if len(usuario.nombre.split()) > 1 else ''
                django_user.is_staff = usuario.rol == 'ADMINISTRADOR'
                django_user.is_active = usuario.activo
            
            # Establecer contraseña (ya viene hasheada del modelo Usuario)
            django_user.password = usuario.password_hash
            django_user.save()
            
            messages.success(request, f'Usuario creado con éxito. {"Tiene acceso al panel admin." if usuario.rol == "ADMINISTRADOR" else "Usuario público creado."}')
    return render(request, 'usuarios/create.html', data)

@login_required(login_url='/accounts/login/')
@never_cache
@permission_required('colbunprojectApp.change_usuario', login_url='/accounts/login/')
@require_http_methods(["GET", "POST"])
def editarUsuario(request, id):
    from django.contrib.auth.models import User
    
    usuario = get_object_or_404(Usuario, pk=id)
    form = UsuarioForm(instance=usuario)
    data = {
        'titulo': 'Editar Usuario',
        'form': form,
        'ruta': '/colbun/usuarios/'
    }
    if request.method == 'POST':
        form = UsuarioForm(request.POST, instance=usuario)
        if form.is_valid():
            # Guardar cambios en Usuario
            usuario = form.save()
            
            # Sincronizar con Django User
            try:
                django_user = User.objects.get(username=usuario.email)
                django_user.email = usuario.email
                django_user.first_name = usuario.nombre.split()[0] if usuario.nombre else ''
                django_user.last_name = ' '.join(usuario.nombre.split()[1:]) if len(usuario.nombre.split()) > 1 else ''
                django_user.is_staff = usuario.rol == 'ADMINISTRADOR'  # Actualizar acceso admin según rol
                django_user.is_active = usuario.activo
                django_user.password = usuario.password_hash  # Sincronizar contraseña si cambió
                django_user.save()
                
                messages.success(request, f'Usuario editado con éxito. {"Ahora tiene acceso al panel admin." if usuario.rol == "ADMINISTRADOR" else "Acceso de usuario público."}')
            except User.DoesNotExist:
                # Si no existe Django User, crearlo
                django_user = User.objects.create(
                    username=usuario.email,
                    email=usuario.email,
                    first_name=usuario.nombre.split()[0] if usuario.nombre else '',
                    last_name=' '.join(usuario.nombre.split()[1:]) if len(usuario.nombre.split()) > 1 else '',
                    is_staff=usuario.rol == 'ADMINISTRADOR',
                    is_active=usuario.activo,
                    password=usuario.password_hash
                )
                messages.success(request, 'Usuario editado y sincronizado con éxito.')
    return render(request, 'usuarios/create.html', data)

@login_required(login_url='/accounts/login/')
@permission_required('colbunprojectApp.delete_usuario', login_url='/accounts/login/')
@require_POST
def eliminarUsuario(request, id):
    usuario = get_object_or_404(Usuario, pk=id)
    usuario.delete()
    messages.success(request, 'Usuario eliminado con éxito')
    return redirect('/colbun/usuarios/')

# ================= RESERVAS =================
@login_required(login_url='/accounts/login/')
@never_cache
@admin_required
def reservas(request):
    filtro = ReservaFiltroForm()
    reservas = Reserva.objects.all().order_by('-fecha_solicitud')

    if request.method == 'POST':
        filtro = ReservaFiltroForm(request.POST)
        estado = request.POST.get('estado')
        tipo_grupo = request.POST.get('tipo_grupo')
        fecha_desde = request.POST.get('fecha_desde')
        fecha_hasta = request.POST.get('fecha_hasta')

        if estado != '':
            reservas = reservas.filter(estado=estado)
        if tipo_grupo != '':
            reservas = reservas.filter(tipo_grupo=tipo_grupo)
        if fecha_desde != '':
            reservas = reservas.filter(fecha_visita__gte=fecha_desde)
        if fecha_hasta != '':
            reservas = reservas.filter(fecha_visita__lte=fecha_hasta)

    paginator = Paginator(reservas, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    data = {
        'titulo': 'Gestión de Reservas',
        'reservas': page_obj,
        'form': filtro
    }
    return render(request, 'reservas/reservas.html', data)

@require_http_methods(["GET", "POST"])
def crearReserva(request):
    """Crea nueva reserva y genera código automático CVA-YYYYMMDD-NNN"""
    form = ReservaForm()
    data = {
        'titulo': 'Solicitar Reserva',
        'form': form,
        'ruta': '/colbun/reservas/'
    }
    if request.method == 'POST':
        form = ReservaForm(request.POST)
        if form.is_valid():
            # Generar código de reserva automático de forma segura
            fecha = datetime.now()
            # Usar agregación Max en lugar de count() para mejor performance
            ultimo_id = Reserva.objects.aggregate(Max('id_reserva'))['id_reserva__max']
            siguiente_id = (ultimo_id or 0) + 1
            codigo = f"CVA-{fecha.strftime('%Y%m%d')}-{siguiente_id:03d}"
            reserva = form.save(commit=False)
            reserva.codigo_reserva = codigo
            reserva.save()
            # Redirigir a la página de confirmación
            return redirect('confirmacion_reserva', id=reserva.id_reserva)
    return render(request, 'reservas/create.html', data)

def confirmacionReserva(request, id):
    reserva = get_object_or_404(Reserva, pk=id)
    data = {
        'reserva': reserva
    }
    return render(request, 'reservas/confirmacion.html', data)

@login_required(login_url='/accounts/login/')
@never_cache
@require_http_methods(["GET", "POST"])
def editarReserva(request, id):
    reserva = get_object_or_404(Reserva, pk=id)
    form = ReservaForm(instance=reserva)
    data = {
        'titulo': 'Editar Reserva',
        'form': form,
        'ruta': '/colbun/reservas/'
    }
    if request.method == 'POST':
        form = ReservaForm(request.POST, instance=reserva)
        if form.is_valid():
            form.save()
            messages.success(request, 'Reserva editada con éxito')
    return render(request, 'reservas/create.html', data)

@login_required(login_url='/accounts/login/')
@never_cache
@require_http_methods(["GET", "POST"])
def aprobarReserva(request, id):
    """
    Aprueba/rechaza reserva y envía email automático si se aprueba.
    Registra el usuario que aprobó para auditoría.
    """
    reserva = get_object_or_404(Reserva, pk=id)
    estado_anterior = reserva.estado
    form = ReservaAprobacionForm(instance=reserva)
    data = {
        'titulo': 'Aprobar/Rechazar Reserva',
        'form': form,
        'reserva': reserva,
        'ruta': 'reservas'
    }
    if request.method == 'POST':
        form = ReservaAprobacionForm(request.POST, instance=reserva)
        if form.is_valid():
            reserva_actualizada = form.save()

            # Obtener usuario aprobador/rechazador si está logueado
            usuario_aprobador = None
            if request.user.is_authenticated:
                try:
                    usuario_aprobador = Usuario.objects.get(email=request.user.email)
                except Usuario.DoesNotExist:
                    pass

            # Si el estado cambió a APROBADA, enviar correo automático
            if estado_anterior != 'APROBADA' and reserva_actualizada.estado == 'APROBADA':
                # Enviar correo de aprobación
                correo_enviado = enviar_correo_aprobacion(reserva_actualizada, usuario_aprobador)

                if correo_enviado:
                    messages.success(request, 'Estado de reserva actualizado y correo de aprobación enviado al coordinador')
                else:
                    messages.warning(request, 'Estado de reserva actualizado, pero hubo un error al enviar el correo de notificación')
            
            # Si el estado cambió a RECHAZADA, enviar correo automático
            elif estado_anterior != 'RECHAZADA' and reserva_actualizada.estado == 'RECHAZADA':
                # Enviar correo de rechazo
                correo_enviado = enviar_correo_rechazo(reserva_actualizada, usuario_aprobador)

                if correo_enviado:
                    messages.success(request, 'Estado de reserva actualizado y correo de rechazo enviado al coordinador')
                else:
                    messages.warning(request, 'Estado de reserva actualizado, pero hubo un error al enviar el correo de notificación')
            else:
                messages.success(request, 'Estado de reserva actualizado')
    return render(request, 'reservas/aprobar.html', data)

@login_required(login_url='/accounts/login/')
@require_POST
def eliminarReserva(request, id):
    reserva = get_object_or_404(Reserva, pk=id)
    reserva.delete()
    messages.success(request, 'Reserva eliminada con éxito')
    return redirect('/colbun/reservas/')

# ================= VISITANTES =================
@login_required(login_url='/accounts/login/')
@never_cache
@admin_required
def visitantes(request):
    visitantes = Visitante.objects.all()
    data = {'titulo': 'Lista de Visitantes', 'visitantes': visitantes}
    return render(request, 'visitantes/visitantes.html', data)

@login_required(login_url='/accounts/login/')
@never_cache
def crearVisitante(request):
    form = VisitanteForm()
    data = {
        'titulo': 'Agregar Visitante',
        'form': form,
        'ruta': '/visitantes/'
    }
    if request.method == 'POST':
        form = VisitanteForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Visitante agregado con éxito')
    return render(request, 'visitantes/create.html', data)

@login_required(login_url='/accounts/login/')
@never_cache
@require_http_methods(["GET", "POST"])
def editarVisitante(request, id):
    visitante = get_object_or_404(Visitante, pk=id)
    form = VisitanteForm(instance=visitante)
    data = {
        'titulo': 'Editar Visitante',
        'form': form,
        'ruta': '/visitantes/'
    }
    if request.method == 'POST':
        form = VisitanteForm(request.POST, instance=visitante)
        if form.is_valid():
            form.save()
            messages.success(request, 'Visitante editado con éxito')
    return render(request, 'visitantes/create.html', data)

@login_required(login_url='/accounts/login/')
@require_POST
def eliminarVisitante(request, id):
    visitante = get_object_or_404(Visitante, pk=id)
    visitante.delete()
    messages.success(request, 'Visitante eliminado con éxito')
    return redirect('/colbun/visitantes/')

# ================= CALIFICACIONES =================
@login_required(login_url='/accounts/login/')
@never_cache
@admin_required
def calificaciones(request):
    calificaciones = Calificacion.objects.all().order_by('-fecha_calificacion')
    data = {'titulo': 'Gestión de Calificaciones', 'calificaciones': calificaciones}
    return render(request, 'calificaciones/calificaciones.html', data)

@login_required(login_url='/accounts/login/')
@never_cache
@require_http_methods(["GET", "POST"])
def crearCalificacion(request):
    """
    Crea una nueva calificación. Requiere login y código de reserva válido.
    """
    form = CalificacionForm()
    data = {
        'titulo': 'Dejar Calificación',
        'form': form,
        'ruta': '/calificaciones/'
    }
    
    if request.method == 'POST':
        form = CalificacionForm(request.POST)
        codigo_reserva = request.POST.get('codigo_reserva', '').strip()
        
        # Validar que se proporcionó un código de reserva
        if not codigo_reserva:
            messages.error(request, 'Por favor ingresa el código de tu reserva.')
            return render(request, 'calificaciones/create.html', data)
        
        # Buscar la reserva por código
        try:
            reserva = Reserva.objects.get(codigo_reserva=codigo_reserva, estado='APROBADA')
        except Reserva.DoesNotExist:
            messages.error(request, 'No se encontró una reserva aprobada con ese código. Verifica que el código sea correcto y que tu reserva haya sido aprobada.')
            return render(request, 'calificaciones/create.html', data)
        
        # Verificar si ya existe una calificación para esta reserva
        if Calificacion.objects.filter(id_reserva=reserva).exists():
            messages.warning(request, 'Ya existe una calificación para esta reserva.')
            return render(request, 'calificaciones/create.html', data)
        
        # Validar el formulario
        if form.is_valid():
            # Obtener el usuario actual
            try:
                usuario = Usuario.objects.get(email=request.user.email)
            except Usuario.DoesNotExist:
                messages.error(request, 'No se pudo identificar tu usuario. Por favor contacta al administrador.')
                return render(request, 'calificaciones/create.html', data)
            
            # Crear la calificación
            calificacion = form.save(commit=False)
            calificacion.id_reserva = reserva
            calificacion.id_usuario_calificador = usuario
            calificacion.save()
            
            messages.success(request, 'Calificación enviada exitosamente. Será revisada antes de publicarse.')
            return redirect('testimonios')
    
    return render(request, 'calificaciones/create.html', data)

@login_required(login_url='/accounts/login/')
@never_cache
@require_http_methods(["GET", "POST"])
def moderarCalificacion(request, id):
    calificacion = get_object_or_404(Calificacion, pk=id)
    form = CalificacionModeracionForm(instance=calificacion)
    data = {
        'titulo': 'Moderar Calificación',
        'form': form,
        'calificacion': calificacion,
        'ruta': '/calificaciones/'
    }
    if request.method == 'POST':
        form = CalificacionModeracionForm(request.POST, instance=calificacion)
        if form.is_valid():
            form.save()
            messages.success(request, 'Calificación moderada con éxito')
    return render(request, 'calificaciones/moderar.html', data)

# ================= CONTENIDO WEB =================
@login_required(login_url='/accounts/login/')
@never_cache
@admin_required
@permission_required('colbunprojectApp.view_contenidoweb', login_url='/accounts/login/')
def contenidos(request):
    filtro = ContenidoFiltroForm()
    contenidos = ContenidoWeb.objects.all().order_by('-fecha_publicacion')

    if request.method == 'POST':
        filtro = ContenidoFiltroForm(request.POST)
        tipo_pagina = request.POST.get('tipo_pagina')
        estado = request.POST.get('estado')

        if tipo_pagina != '':
            contenidos = contenidos.filter(tipo_pagina=tipo_pagina)
        if estado != '':
            contenidos = contenidos.filter(estado=estado)

    data = {
        'titulo': 'Gestión de Contenido Web',
        'contenidos': contenidos,
        'form': filtro
    }
    return render(request, 'contenidos/contenidos.html', data)

@login_required(login_url='/accounts/login/')
@never_cache
@permission_required('colbunprojectApp.add_contenidoweb', login_url='/accounts/login/')
def crearContenido(request):
    form = ContenidoWebForm()
    data = {
        'titulo': 'Crear Contenido Web',
        'form': form,
        'ruta': '/contenidos/'
    }
    if request.method == 'POST':
        form = ContenidoWebForm(request.POST, request.FILES)
        if form.is_valid():
            contenido = form.save(commit=False)
            if contenido.estado == 'PUBLICADO':
                contenido.fecha_publicacion = datetime.now()
            contenido.save()
            messages.success(request, 'Contenido creado con éxito')
            return redirect('/colbun/contenidos/')
    return render(request, 'contenidos/create.html', data)

@login_required(login_url='/accounts/login/')
@never_cache
@permission_required('colbunprojectApp.change_contenidoweb', login_url='/accounts/login/')
@require_http_methods(["GET", "POST"])
def editarContenido(request, id):
    contenido = get_object_or_404(ContenidoWeb, pk=id)
    form = ContenidoWebForm(instance=contenido)
    data = {
        'titulo': 'Editar Contenido Web',
        'form': form,
        'contenido': contenido,
        'ruta': '/contenidos/'
    }
    if request.method == 'POST':
        form = ContenidoWebForm(request.POST, request.FILES, instance=contenido)
        if form.is_valid():
            form.save()
            messages.success(request, 'Contenido editado con éxito')
            return redirect('/colbun/contenidos/')
    return render(request, 'contenidos/create.html', data)

@login_required(login_url='/accounts/login/')
@permission_required('colbunprojectApp.delete_contenidoweb', login_url='/accounts/login/')
@require_POST
def eliminarContenido(request, id):
    contenido = get_object_or_404(ContenidoWeb, pk=id)
    contenido.delete()
    messages.success(request, 'Contenido eliminado con éxito')
    return redirect('/colbun/contenidos/')

# ================= MULTIMEDIA / GALERÍA =================
@login_required(login_url='/accounts/login/')
@never_cache
@admin_required
def multimedia(request):
    archivos = Multimedia.objects.all().order_by('-fecha_subida')
    data = {'titulo': 'Gestión de Galería', 'multimedia': archivos}
    return render(request, 'multimedia/multimedia.html', data)

@login_required(login_url='/accounts/login/')
@never_cache
def subirMultimedia(request):
    form = MultimediaForm()
    data = {
        'titulo': 'Subir Archivo Multimedia',
        'form': form,
        'ruta': '/multimedia/'
    }
    if request.method == 'POST' and request.FILES['url_almacenamiento']:
        form = MultimediaForm(request.POST, request.FILES)
        if form.is_valid():
            FileSystemStorage(location='media/multimedia/')
            form.save()
            messages.success(request, 'Archivo subido con éxito')
    return render(request, 'multimedia/createp.html', data)

@login_required(login_url='/accounts/login/')
@require_POST
def eliminarMultimedia(request, id):
    archivo = get_object_or_404(Multimedia, pk=id)
    if archivo.url_almacenamiento:
        archivo.url_almacenamiento.delete()
    archivo.delete()
    messages.success(request, 'Archivo multimedia eliminado con éxito')
    return redirect('/colbun/multimedia/')


# ================= ESTADÍSTICAS =================
@login_required(login_url='/accounts/login/')
@never_cache
@admin_required
def estadisticas(request):
    estadisticas = Estadistica.objects.all().order_by('-fecha')
    data = {'titulo': 'Estadísticas del Centro', 'estadisticas': estadisticas}
    return render(request, 'estadisticas/estadisticas.html', data)

@login_required(login_url='/accounts/login/')
@never_cache
def crearEstadistica(request):
    form = EstadisticaForm()
    data = {
        'titulo': 'Registrar Estadísticas',
        'form': form,
        'ruta': '/estadisticas/'
    }
    if request.method == 'POST':
        form = EstadisticaForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Estadísticas registradas con éxito')
    return render(request, 'estadisticas/create.html', data)

@login_required(login_url='/accounts/login/')
@never_cache
def exportarEstadisticasExcel(request, fecha_desde, fecha_hasta):
    """
    Exporta estadísticas a Excel (.xls) con filtro de rango de fechas.
    Parámetros: fecha_desde y fecha_hasta ('0' para omitir filtro).
    """
    response = HttpResponse(content_type='application/ms-excel')
    response['Content-Disposition'] = 'attachment; filename=estadisticas_colbun.xls'

    archivo = xlwt.Workbook(encoding='utf-8')
    hoja = archivo.add_sheet('Estadísticas')
    row_num = 0
    font_style = xlwt.XFStyle()
    font_style.font.bold = True

    columnas = ['Fecha', 'Total Visitantes', 'Visitantes Colegios', 'Visitantes Turistas', 'Reservas Aprobadas', 'Visitas Web']

    for i in range(len(columnas)):
        hoja.write(row_num, i, columnas[i], font_style)

    font_style = xlwt.XFStyle()

    filas = Estadistica.objects.all().values_list('fecha', 'total_visitantes', 'visitantes_colegios', 'visitantes_turistas', 'reservas_aprobadas', 'visitas_web')

    if fecha_desde != '0':
        filas = filas.filter(fecha__gte=fecha_desde)
    if fecha_hasta != '0':
        filas = filas.filter(fecha__lte=fecha_hasta)

    for f in filas:
        row_num += 1
        for col_num in range(len(f)):
            hoja.write(row_num, col_num, str(f[col_num]), font_style)

    archivo.save(response)
    return response

# ================= MODERACIÓN DE TESTIMONIOS =================
@login_required(login_url='/accounts/login/')
@never_cache
@admin_required
def moderarTestimonios(request):
    """
    Vista para moderar testimonios/calificaciones.
    Permite filtrar por estado (pendiente/aprobado/rechazado) y puntuación.
    """
    from .forms import TestimonioFiltroForm
    
    filtro = TestimonioFiltroForm()
    testimonios = Calificacion.objects.all().order_by('-fecha_calificacion')
    
    # Contadores para badges
    total = testimonios.count()
    pendientes = testimonios.filter(publicado=False, id_usuario_moderador__isnull=True).count()
    aprobados = testimonios.filter(publicado=True).count()
    rechazados = testimonios.filter(publicado=False, id_usuario_moderador__isnull=False).count()
    
    if request.method == 'POST':
        filtro = TestimonioFiltroForm(request.POST)
        estado = request.POST.get('estado')
        puntuacion = request.POST.get('puntuacion')
        
        if estado == 'pendiente':
            testimonios = testimonios.filter(publicado=False, id_usuario_moderador__isnull=True)
        elif estado == 'aprobado':
            testimonios = testimonios.filter(publicado=True)
        elif estado == 'rechazado':
            testimonios = testimonios.filter(publicado=False, id_usuario_moderador__isnull=False)
        
        if puntuacion != '':
            testimonios = testimonios.filter(puntuacion=int(puntuacion))
    
    paginator = Paginator(testimonios, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    data = {
        'titulo': 'Moderación de Testimonios',
        'testimonios': page_obj,
        'form': filtro,
        'total': total,
        'pendientes': pendientes,
        'aprobados': aprobados,
        'rechazados': rechazados,
    }
    return render(request, 'testimonios/moderar.html', data)

@login_required(login_url='/accounts/login/')
@never_cache
@admin_required
@require_POST
def aprobarTestimonio(request, id):
    """Aprueba un testimonio y registra el moderador"""
    testimonio = get_object_or_404(Calificacion, pk=id)
    
    # Obtener usuario moderador
    try:
        moderador = Usuario.objects.get(email=request.user.email)
    except Usuario.DoesNotExist:
        moderador = None
    
    testimonio.publicado = True
    testimonio.id_usuario_moderador = moderador
    testimonio.save()
    
    messages.success(request, 'Testimonio aprobado y publicado exitosamente')
    return redirect('moderar_testimonios')

@login_required(login_url='/accounts/login/')
@never_cache
@admin_required
@require_POST
def rechazarTestimonio(request, id):
    """Rechaza un testimonio y registra el moderador"""
    testimonio = get_object_or_404(Calificacion, pk=id)
    
    # Obtener usuario moderador
    try:
        moderador = Usuario.objects.get(email=request.user.email)
    except Usuario.DoesNotExist:
        moderador = None
    
    testimonio.publicado = False
    testimonio.id_usuario_moderador = moderador
    testimonio.save()
    
    messages.success(request, 'Testimonio rechazado')
    return redirect('moderar_testimonios')

@login_required(login_url='/accounts/login/')
@admin_required
@require_POST
def eliminarTestimonio(request, id):
    """Elimina un testimonio permanentemente"""
    testimonio = get_object_or_404(Calificacion, pk=id)
    testimonio.delete()
    messages.success(request, 'Testimonio eliminado permanentemente')
    return redirect('moderar_testimonios')

# ================= SECCIONES DEL PORTAL =================
@login_required(login_url='/accounts/login/')
@never_cache
@admin_required
def seccionesPortal(request):
    """Lista las 6 secciones del portal para editar"""
    secciones = SeccionPortal.objects.all().order_by('seccion')
    data = {
        'titulo': 'Editar Secciones del Portal',
        'secciones': secciones
    }
    return render(request, 'secciones/lista.html', data)

@login_required(login_url='/accounts/login/')
@never_cache
@admin_required
@require_http_methods(["GET", "POST"])
def editarSeccion(request, seccion_tipo):
    """Edita una sección específica del portal"""
    seccion = get_object_or_404(SeccionPortal, seccion=seccion_tipo)
    
    if request.method == 'POST':
        # Actualizar solo los campos relevantes según la sección
        if seccion_tipo == 'HERO':
            seccion.hero_titulo = request.POST.get('hero_titulo')
            seccion.hero_subtitulo = request.POST.get('hero_subtitulo')
            seccion.hero_descripcion = request.POST.get('hero_descripcion')
        
        elif seccion_tipo == 'INFO_CARDS':
            seccion.horarios_dias = request.POST.get('horarios_dias')
            seccion.horarios_horas = request.POST.get('horarios_horas')
            seccion.horarios_nota = request.POST.get('horarios_nota')
            seccion.capacidad_numero = request.POST.get('capacidad_numero')
            seccion.capacidad_texto = request.POST.get('capacidad_texto')
            seccion.capacidad_nota = request.POST.get('capacidad_nota')
            seccion.ubicacion_region = request.POST.get('ubicacion_region')
            seccion.ubicacion_ciudad = request.POST.get('ubicacion_ciudad')
            seccion.ubicacion_mapa_url = request.POST.get('ubicacion_mapa_url')
        
        elif seccion_tipo == 'EXPERIENCIAS':
            seccion.exp_titulo = request.POST.get('exp_titulo')
            seccion.exp1_icono = request.POST.get('exp1_icono')
            seccion.exp1_titulo = request.POST.get('exp1_titulo')
            seccion.exp1_descripcion = request.POST.get('exp1_descripcion')
            seccion.exp2_icono = request.POST.get('exp2_icono')
            seccion.exp2_titulo = request.POST.get('exp2_titulo')
            seccion.exp2_descripcion = request.POST.get('exp2_descripcion')
            seccion.exp3_icono = request.POST.get('exp3_icono')
            seccion.exp3_titulo = request.POST.get('exp3_titulo')
            seccion.exp3_descripcion = request.POST.get('exp3_descripcion')
            seccion.exp4_icono = request.POST.get('exp4_icono')
            seccion.exp4_titulo = request.POST.get('exp4_titulo')
            seccion.exp4_descripcion = request.POST.get('exp4_descripcion')
        
        elif seccion_tipo == 'CTA':
            seccion.cta_titulo = request.POST.get('cta_titulo')
            seccion.cta_descripcion = request.POST.get('cta_descripcion')
        
        elif seccion_tipo == 'FOOTER':
            seccion.footer_titulo = request.POST.get('footer_titulo')
            seccion.footer_subtitulo = request.POST.get('footer_subtitulo')
            seccion.footer_email = request.POST.get('footer_email')
            seccion.footer_telefono = request.POST.get('footer_telefono')
            seccion.footer_direccion = request.POST.get('footer_direccion')
            seccion.footer_copyright = request.POST.get('footer_copyright')
        
        # Actualizar estado activo
        seccion.activo = request.POST.get('activo') == 'on'
        seccion.save()
        
        messages.success(request, f'Sección "{seccion.get_seccion_display()}" actualizada exitosamente')
        return redirect('secciones_portal')
    
    data = {
        'titulo': f'Editar {seccion.get_seccion_display()}',
        'seccion': seccion,
        'seccion_tipo': seccion_tipo,
    }
    return render(request, 'secciones/editar.html', data)