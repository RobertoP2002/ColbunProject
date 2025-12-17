from django.db import models
from django.contrib.auth.hashers import make_password
from django.core.exceptions import ValidationError

class Usuario(models.Model):
    """Modelo de usuarios del sistema con roles y permisos"""
    TIPO_USUARIO_CHOICES = [
        ('VISITANTE', 'Visitante'),
        ('INSTITUCIONAL', 'Institucional'),
        ('PERSONAL', 'Personal'),
    ]
    
    ROL_CHOICES = [
        ('ADMINISTRADOR', 'Administrador'),
        ('PUBLICO', 'Público'),
    ]
    
    id_usuario = models.AutoField(primary_key=True)
    tipo_usuario = models.CharField(max_length=20, choices=TIPO_USUARIO_CHOICES)
    rol = models.CharField(max_length=20, choices=ROL_CHOICES, default='PUBLICO')
    nombre = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    password_hash = models.CharField(max_length=255)
    telefono = models.CharField(max_length=15, null=True, blank=True)
    institucion = models.CharField(max_length=100, null=True, blank=True)
    requiere_login = models.BooleanField(default=False)
    activo = models.BooleanField(default=True)
    fecha_creacion = models.DateField(auto_now_add=True)
    
    def save(self, *args, **kwargs):
        """Hashea el password automáticamente antes de guardar"""
        if self.password_hash and not self.password_hash.startswith('pbkdf2_'):
            self.password_hash = make_password(self.password_hash)
        super().save(*args, **kwargs)
    
    def __str__(self):
        return f"{self.nombre} - {self.rol}"
    
    class Meta:
        db_table = 'usuarios'


class Reserva(models.Model):
    """Reservas de visitas con validación de capacidad (max 45 visitantes)"""
    ESTADO_CHOICES = [
        ('PENDIENTE', 'Pendiente'),
        ('APROBADA', 'Aprobada'),
        ('RECHAZADA', 'Rechazada'),
    ]
    
    TIPO_GRUPO_CHOICES = [
        ('COLEGIO', 'Colegio'),
        ('UNIVERSIDAD', 'Universidad'),
        ('EMPRESA', 'Empresa'),
        ('TURISTAS', 'Turistas'),
        ('OTRO', 'Otro'),
    ]
    
    id_reserva = models.AutoField(primary_key=True)
    codigo_reserva = models.CharField(max_length=50, unique=True)
    id_usuario_solicitante = models.ForeignKey(Usuario, on_delete=models.CASCADE, related_name='reservas_solicitadas', null=True, blank=True)
    nombre_coordinador = models.CharField(max_length=100, help_text='Nombre completo del coordinador de la visita', default='Sin especificar')
    email_coordinador = models.EmailField(help_text='Correo electrónico para notificaciones', default='')
    fecha_visita = models.DateField()
    hora_inicio = models.TimeField()
    numero_visitantes = models.IntegerField(help_text='Máximo 45 visitantes')
    tipo_grupo = models.CharField(max_length=20, choices=TIPO_GRUPO_CHOICES)
    nombre_institucion = models.CharField(max_length=100)
    observaciones = models.TextField(max_length=500, null=True, blank=True)
    estado = models.CharField(max_length=20, choices=ESTADO_CHOICES, default='PENDIENTE')
    motivo_rechazo = models.TextField(max_length=300, null=True, blank=True)
    id_usuario_aprobador = models.ForeignKey(Usuario, on_delete=models.SET_NULL, null=True, blank=True, related_name='reservas_aprobadas')
    fecha_solicitud = models.DateField(auto_now_add=True)
    
    def clean(self):
        """Valida capacidad (1-45) y fecha (hoy hasta 2026)"""
        from datetime import date

        # Validar número de visitantes
        if self.numero_visitantes and self.numero_visitantes > 45:
            raise ValidationError({'numero_visitantes': 'El número de visitantes no puede superar 45 personas.'})
        if self.numero_visitantes and self.numero_visitantes < 1:
            raise ValidationError({'numero_visitantes': 'El número de visitantes debe ser al menos 1.'})

        # Validar fecha de visita
        if self.fecha_visita:
            hoy = date.today()
            if self.fecha_visita < hoy:
                raise ValidationError({'fecha_visita': 'La fecha de visita no puede ser anterior al día de hoy.'})
            if self.fecha_visita.year > 2026:
                raise ValidationError({'fecha_visita': 'La fecha de visita no puede ser posterior al año 2026.'})

    def save(self, *args, **kwargs):
        self.full_clean()
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.codigo_reserva} - {self.nombre_institucion}"

    class Meta:
        db_table = 'reservas'


class Visitante(models.Model):
    TIPO_VISITANTE_CHOICES = [
        ('ESTUDIANTE', 'Estudiante'),
        ('DOCENTE', 'Docente'),
        ('ADULTO', 'Adulto'),
        ('MENOR', 'Menor'),
    ]
    
    id_visitante = models.AutoField(primary_key=True)
    id_reserva = models.ForeignKey(Reserva, on_delete=models.CASCADE, related_name='visitantes')
    nombre = models.CharField(max_length=100)
    rut = models.CharField(max_length=12)
    edad = models.IntegerField(null=True, blank=True)
    tipo_visitante = models.CharField(max_length=20, choices=TIPO_VISITANTE_CHOICES)
    
    def __str__(self):
        return f"{self.nombre} - {self.rut}"
    
    class Meta:
        db_table = 'visitantes'


class Calificacion(models.Model):
    id_calificacion = models.AutoField(primary_key=True)
    id_reserva = models.ForeignKey(Reserva, on_delete=models.CASCADE, related_name='calificaciones')
    id_usuario_calificador = models.ForeignKey(Usuario, on_delete=models.CASCADE, related_name='calificaciones_dadas')
    puntuacion = models.IntegerField(help_text='Puntuación del 1 al 5')
    comentario = models.TextField(max_length=500)
    publicado = models.BooleanField(default=False)
    id_usuario_moderador = models.ForeignKey(Usuario, on_delete=models.SET_NULL, null=True, blank=True, related_name='calificaciones_moderadas')
    fecha_calificacion = models.DateField(auto_now_add=True)
    
    def __str__(self):
        return f"Calificación {self.puntuacion}/5 - Reserva {self.id_reserva.codigo_reserva}"
    
    class Meta:
        db_table = 'calificaciones'


class NotificacionEmail(models.Model):
    """Registro de emails enviados (aprobación, rechazo, recordatorios) con estado de envío"""
    TIPO_NOTIFICACION_CHOICES = [
        ('CONFIRMACION', 'Confirmación de Solicitud'),
        ('APROBACION', 'Aprobación de Reserva'),
        ('RECHAZO', 'Rechazo de Reserva'),
        ('RECORDATORIO', 'Recordatorio de Visita'),
    ]
    
    ESTADO_ENVIO_CHOICES = [
        ('PENDIENTE', 'Pendiente'),
        ('ENVIADO', 'Enviado'),
        ('FALLIDO', 'Fallido'),
    ]
    
    id_notificacion = models.AutoField(primary_key=True)
    id_reserva = models.ForeignKey(Reserva, on_delete=models.CASCADE, related_name='notificaciones')
    id_usuario_generador = models.ForeignKey(Usuario, on_delete=models.SET_NULL, null=True, blank=True, related_name='notificaciones_generadas')
    tipo_notificacion = models.CharField(max_length=20, choices=TIPO_NOTIFICACION_CHOICES)
    destinatario_email = models.EmailField()
    asunto = models.CharField(max_length=200)
    estado_envio = models.CharField(max_length=20, choices=ESTADO_ENVIO_CHOICES, default='PENDIENTE')
    fecha_envio = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.tipo_notificacion} - {self.destinatario_email}"
    
    class Meta:
        db_table = 'notificaciones_email'


class Estadistica(models.Model):
    id_estadistica = models.AutoField(primary_key=True)
    fecha = models.DateField(unique=True)
    total_visitantes = models.IntegerField(default=0)
    visitantes_colegios = models.IntegerField(default=0)
    visitantes_turistas = models.IntegerField(default=0)
    reservas_aprobadas = models.IntegerField(default=0)
    visitas_web = models.IntegerField(default=0)
    id_usuario_actualizacion = models.ForeignKey(Usuario, on_delete=models.SET_NULL, null=True, blank=True, related_name='estadisticas_actualizadas')
    
    def __str__(self):
        return f"Estadísticas {self.fecha}"
    
    class Meta:
        db_table = 'estadisticas'


class ContenidoWeb(models.Model):
    TIPO_PAGINA_CHOICES = [
        ('INICIO', 'Página de Inicio'),
        ('HISTORIA', 'Historia del Museo'),
        ('HORARIOS', 'Horarios y Contacto'),
        ('GALERIA', 'Galería de Fotos'),
        ('NOTICIAS', 'Noticias'),
    ]

    ESTADO_CHOICES = [
        ('BORRADOR', 'Borrador'),
        ('PUBLICADO', 'Publicado'),
        ('ARCHIVADO', 'Archivado'),
    ]

    id_contenido = models.AutoField(primary_key=True)
    tipo_pagina = models.CharField(max_length=20, choices=TIPO_PAGINA_CHOICES)
    titulo = models.CharField(max_length=200)
    cuerpo_texto = models.TextField()
    imagen = models.ImageField(upload_to='noticias/', null=True, blank=True, help_text='Imagen principal de la noticia')
    estado = models.CharField(max_length=20, choices=ESTADO_CHOICES, default='BORRADOR')
    id_usuario_autor = models.ForeignKey(Usuario, on_delete=models.SET_NULL, null=True, blank=True, related_name='contenidos_creados')
    fecha_publicacion = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return f"{self.titulo} - {self.tipo_pagina}"

    class Meta:
        db_table = 'contenido_web'


class Multimedia(models.Model):
    """
    Modelo para archivos multimedia.
    Puede usarse como:
    1. Galería pública independiente (id_contenido=None)
    2. Archivos adjuntos a ContenidoWeb (id_contenido!=None)
    """
    TIPO_CHOICES = [
        ('IMAGEN', 'Imagen'),
        ('VIDEO', 'Video'),
        ('DOCUMENTO', 'Documento'),
    ]
    
    CATEGORIA_CHOICES = [
        ('EXPOSICIONES', 'Exposiciones'),
        ('EVENTOS', 'Eventos'),
        ('HISTORIA', 'Historia del Museo'),
        ('GENERAL', 'General'),
    ]
    
    id_multimedia = models.AutoField(primary_key=True)
    id_contenido = models.ForeignKey(ContenidoWeb, on_delete=models.CASCADE, related_name='archivos_multimedia', null=True, blank=True, help_text='Opcional: asociar a un contenido web específico')
    id_usuario_subida = models.ForeignKey(Usuario, on_delete=models.SET_NULL, null=True, blank=True, related_name='archivos_subidos')
    nombre_archivo = models.CharField(max_length=200)
    tipo = models.CharField(max_length=20, choices=TIPO_CHOICES)
    categoria = models.CharField(max_length=20, choices=CATEGORIA_CHOICES, default='GENERAL', help_text='Categoría para organizar galería')
    descripcion = models.TextField(max_length=500, blank=True, null=True, help_text='Descripción opcional del archivo')
    url_almacenamiento = models.FileField(upload_to='multimedia/', null=True)
    fecha_subida = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.nombre_archivo} - {self.tipo}"
    
    class Meta:
        db_table = 'multimedia'


class SeccionPortal(models.Model):
    """
    Modelo simplificado para editar las 6 secciones de la página de inicio.
    Cada sección tiene campos específicos según su contenido.
    """
    SECCION_CHOICES = [
        ('HERO', '1. Hero - Sección Principal'),
        ('INFO_CARDS', '2. Tarjetas de Información'),
        ('EXPERIENCIAS', '3. ¿Qué Encontrarás?'),
        ('NOTICIAS', '4. Últimas Noticias'),
        ('CTA', '5. Llamado a la Acción'),
        ('FOOTER', '6. Pie de Página'),
    ]
    
    id_seccion = models.AutoField(primary_key=True)
    seccion = models.CharField(max_length=20, choices=SECCION_CHOICES, unique=True, help_text='Sección de la página a editar')
    activo = models.BooleanField(default=True, help_text='Mostrar/ocultar esta sección')
    
    # HERO - Sección 1
    hero_titulo = models.CharField(max_length=200, blank=True, null=True, help_text='Título principal del hero')
    hero_subtitulo = models.CharField(max_length=200, blank=True, null=True, help_text='Subtítulo del hero')
    hero_descripcion = models.TextField(max_length=500, blank=True, null=True, help_text='Descripción del hero')
    
    # INFO CARDS - Sección 2
    horarios_dias = models.CharField(max_length=100, blank=True, null=True, help_text='Ej: Martes a Domingo')
    horarios_horas = models.CharField(max_length=100, blank=True, null=True, help_text='Ej: 10:00 - 17:00 hrs')
    horarios_nota = models.CharField(max_length=200, blank=True, null=True, help_text='Ej: Abierto fines de semana')
    
    capacidad_numero = models.IntegerField(blank=True, null=True, help_text='Ej: 45')
    capacidad_texto = models.CharField(max_length=100, blank=True, null=True, help_text='Ej: personas')
    capacidad_nota = models.CharField(max_length=200, blank=True, null=True, help_text='Ej: Reserva obligatoria')
    
    ubicacion_region = models.CharField(max_length=100, blank=True, null=True, help_text='Ej: Región del Biobío')
    ubicacion_ciudad = models.CharField(max_length=100, blank=True, null=True, help_text='Ej: Quilaco-Santa Bárbara, Chile')
    ubicacion_mapa_url = models.URLField(blank=True, null=True, help_text='URL de Google Maps')
    
    # EXPERIENCIAS - Sección 3
    exp_titulo = models.CharField(max_length=200, blank=True, null=True, help_text='Título de la sección')
    
    exp1_icono = models.CharField(max_length=50, blank=True, null=True, default='bi-water', help_text='Ícono Bootstrap (ej: bi-water)')
    exp1_titulo = models.CharField(max_length=100, blank=True, null=True, help_text='Título de la experiencia 1')
    exp1_descripcion = models.CharField(max_length=200, blank=True, null=True, help_text='Descripción breve')
    
    exp2_icono = models.CharField(max_length=50, blank=True, null=True, default='bi-tree-fill')
    exp2_titulo = models.CharField(max_length=100, blank=True, null=True)
    exp2_descripcion = models.CharField(max_length=200, blank=True, null=True)
    
    exp3_icono = models.CharField(max_length=50, blank=True, null=True, default='bi-award-fill')
    exp3_titulo = models.CharField(max_length=100, blank=True, null=True)
    exp3_descripcion = models.CharField(max_length=200, blank=True, null=True)
    
    exp4_icono = models.CharField(max_length=50, blank=True, null=True, default='bi-camera-fill')
    exp4_titulo = models.CharField(max_length=100, blank=True, null=True)
    exp4_descripcion = models.CharField(max_length=200, blank=True, null=True)
    
    # CTA - Sección 5
    cta_titulo = models.CharField(max_length=200, blank=True, null=True, help_text='Título del llamado a la acción')
    cta_descripcion = models.TextField(max_length=500, blank=True, null=True, help_text='Descripción motivacional')
    
    # FOOTER - Sección 6
    footer_titulo = models.CharField(max_length=200, blank=True, null=True, help_text='Título del footer')
    footer_subtitulo = models.CharField(max_length=200, blank=True, null=True, help_text='Subtítulo del footer')
    footer_email = models.EmailField(blank=True, null=True, help_text='Email de contacto')
    footer_telefono = models.CharField(max_length=50, blank=True, null=True, help_text='Teléfono de contacto')
    footer_direccion = models.CharField(max_length=200, blank=True, null=True, help_text='Dirección')
    footer_copyright = models.CharField(max_length=200, blank=True, null=True, help_text='Texto de copyright')
    
    fecha_actualizacion = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"{self.get_seccion_display()}"
    
    class Meta:
        db_table = 'secciones_portal'
        verbose_name = 'Sección del Portal'
        verbose_name_plural = 'Secciones del Portal'