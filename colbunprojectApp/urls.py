from django.urls import path
from .views import (
    # Usuarios
    usuarios, crearUsuario, editarUsuario, eliminarUsuario,
    # Reservas
    reservas, crearReserva, confirmacionReserva, editarReserva, aprobarReserva, eliminarReserva,
    # Visitantes
    visitantes, crearVisitante, editarVisitante, eliminarVisitante,
    # Calificaciones
    calificaciones, crearCalificacion, moderarCalificacion,
    # Moderación de Testimonios
    moderarTestimonios, aprobarTestimonio, rechazarTestimonio, eliminarTestimonio,
    # Contenido Web
    contenidos, crearContenido, editarContenido, eliminarContenido,
    # Multimedia
    multimedia, subirMultimedia, eliminarMultimedia,
    # Estadísticas
    estadisticas, crearEstadistica, exportarEstadisticasExcel,
    # Secciones del Portal
    seccionesPortal, editarSeccion,
    # Portal Público
    portal, galeria, testimonios, registroPublico
)

urlpatterns = [
    # Portal Público
    path('', portal, name='portal'),
    path('galeria/', galeria, name='galeria'),
    path('testimonios/', testimonios, name='testimonios'),
    path('registro/', registroPublico, name='registro'),
    
    # Usuarios
    path('usuarios/', usuarios, name='usuarios'),
    path('cusuario/', crearUsuario, name='cusuario'),
    path('editusuario/<int:id>', editarUsuario, name='eusuario'),
    path('eliminarusuario/<int:id>', eliminarUsuario),
    
    # Reservas
    path('reservas/', reservas, name='reservas'),
    path('creserva/', crearReserva, name='creserva'),
    path('confirmacionreserva/<int:id>', confirmacionReserva, name='confirmacion_reserva'),
    path('editreserva/<int:id>', editarReserva, name='ereserva'),
    path('aprobarreserva/<int:id>', aprobarReserva, name='areserva'),
    path('eliminarreserva/<int:id>', eliminarReserva),
    
    # Visitantes
    path('visitantes/', visitantes, name='visitantes'),
    path('cvisitante/', crearVisitante, name='cvisitante'),
    path('editvisitante/<int:id>', editarVisitante, name='evisitante'),
    path('eliminarvisitante/<int:id>', eliminarVisitante),
    
    # Calificaciones
    path('calificaciones/', calificaciones, name='calificaciones'),
    path('ccalificacion/', crearCalificacion, name='ccalificacion'),
    path('moderarcalificacion/<int:id>', moderarCalificacion, name='mcalificacion'),
    
    # Contenido Web
    path('contenidos/', contenidos, name='contenidos'),
    path('ccontenido/', crearContenido, name='ccontenido'),
    path('editcontenido/<int:id>', editarContenido, name='econtenido'),
    path('eliminarcontenido/<int:id>', eliminarContenido),
    
    # Multimedia
    path('multimedia/', multimedia, name='multimedia'),
    path('cmultimedia/', subirMultimedia, name='cmultimedia'),
    path('eliminarmultimedia/<int:id>', eliminarMultimedia),
    
    # Estadísticas
    path('estadisticas/', estadisticas, name='estadisticas'),
    path('cestadistica/', crearEstadistica, name='cestadistica'),
    path('estadisticasexcel/<str:fecha_desde>/<str:fecha_hasta>', exportarEstadisticasExcel),
    
    # Moderación de Testimonios
    path('moderar-testimonios/', moderarTestimonios, name='moderar_testimonios'),
    path('aprobar-testimonio/<int:id>', aprobarTestimonio, name='aprobar_testimonio'),
    path('rechazar-testimonio/<int:id>', rechazarTestimonio, name='rechazar_testimonio'),
    path('eliminar-testimonio/<int:id>', eliminarTestimonio, name='eliminar_testimonio'),
    
    # Secciones del Portal
    path('secciones-portal/', seccionesPortal, name='secciones_portal'),
    path('editar-seccion/<str:seccion_tipo>', editarSeccion, name='editar_seccion'),
]