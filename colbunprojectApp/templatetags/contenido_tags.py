from django import template
from colbunprojectApp.models import ContenidoWeb

register = template.Library()

@register.simple_tag
def get_contenido(tipo_pagina, campo='cuerpo_texto', default=''):
    """
    Obtiene un contenido específico de la base de datos.
    
    Uso en templates:
        {% load contenido_tags %}
        {% get_contenido 'INICIO' 'titulo' 'Título por defecto' %}
        {% get_contenido 'HORARIOS' 'cuerpo_texto' %}
    
    Args:
        tipo_pagina: Tipo de página (INICIO, HISTORIA, HORARIOS, etc.)
        campo: Campo a obtener (titulo, cuerpo_texto, imagen)
        default: Valor por defecto si no existe el contenido
    
    Returns:
        El valor del campo solicitado o el valor por defecto
    """
    try:
        contenido = ContenidoWeb.objects.filter(
            tipo_pagina=tipo_pagina,
            estado='PUBLICADO'
        ).first()
        
        if contenido:
            valor = getattr(contenido, campo, default)
            return valor if valor else default
        return default
    except Exception:
        return default


@register.inclusion_tag('components/contenido_editable.html')
def contenido_editable(tipo_pagina, identificador, default_texto='', tag='p', css_class=''):
    """
    Renderiza un contenido editable con indicador visual para admins.
    
    Uso en templates:
        {% load contenido_tags %}
        {% contenido_editable 'INICIO' 'hero-titulo' 'Centro de Visitantes' 'h1' 'hero-title' %}
    
    Args:
        tipo_pagina: Tipo de página
        identificador: Identificador único del contenido
        default_texto: Texto por defecto
        tag: Tag HTML (p, h1, h2, span, etc.)
        css_class: Clases CSS
    
    Returns:
        HTML renderizado con el contenido
    """
    try:
        contenido = ContenidoWeb.objects.filter(
            tipo_pagina=tipo_pagina,
            estado='PUBLICADO'
        ).first()
        
        texto = default_texto
        if contenido:
            # Buscar en el cuerpo_texto si contiene el identificador
            # Formato esperado: [identificador]Texto aquí[/identificador]
            import re
            pattern = f'\\[{identificador}\\](.*?)\\[/{identificador}\\]'
            match = re.search(pattern, contenido.cuerpo_texto, re.DOTALL)
            if match:
                texto = match.group(1).strip()
            elif identificador == 'titulo':
                texto = contenido.titulo
        
        return {
            'texto': texto,
            'tag': tag,
            'css_class': css_class,
            'tipo_pagina': tipo_pagina,
            'identificador': identificador,
        }
    except Exception:
        return {
            'texto': default_texto,
            'tag': tag,
            'css_class': css_class,
            'tipo_pagina': tipo_pagina,
            'identificador': identificador,
        }


@register.filter
def get_item(dictionary, key):
    """
    Obtiene un item de un diccionario en templates.
    
    Uso: {{ mi_dict|get_item:"clave" }}
    """
    if dictionary:
        return dictionary.get(key)
    return None
