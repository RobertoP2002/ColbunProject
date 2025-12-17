import re

# Read the file
with open(r'c:\Users\rober\Desktop\Ultima versi0on\colbunproject\templates\portal\inicio.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Define all the replacements
replacements = [
    # hero_descripcion
    (r'{{ hero\.hero_descripcion\|default:"Descubre la magia de la energía hidroeléctrica, el ciclo del agua y la\r?\n\s*biodiversidad en un entorno natural único\." }}',
     '{{ hero.hero_descripcion|default:"Descubre la magia de la energía hidroeléctrica, el ciclo del agua y la biodiversidad en un entorno natural único." }}'),
    
    # horarios_nota
    (r'{{ info\.horarios_nota\|default:"Abierto fines de\r?\n\s*semana" }}',
     '{{ info.horarios_nota|default:"Abierto fines de semana" }}'),
    
    # capacidad_texto
    (r'{{ info\.capacidad_numero\|default:"45" }} {{ info\.capacidad_texto\|default:"personas"\r?\n\s*}}',
     '{{ info.capacidad_numero|default:"45" }} {{ info.capacidad_texto|default:"personas" }}'),
    
    # capacidad_nota
    (r'{{ info\.capacidad_nota\|default:"Reserva\r?\n\s*obligatoria" }}',
     '{{ info.capacidad_nota|default:"Reserva obligatoria" }}'),
    
    # exp1_icono
    (r'<i class="bi {{ experiencias\.exp1_icono\|default:\'bi-water\' }}"\r?\n\s*style="font-size: 3\.5rem; color: var\(--colbun-secondary\);"></i>',
     '<i class="bi {{ experiencias.exp1_icono|default:\'bi-water\' }}" style="font-size: 3.5rem; color: var(--colbun-secondary);"></i>'),
    
    # exp1_descripcion
    (r'{{ experiencias\.exp1_descripcion\|default:"Aprende cómo generamos energía\r?\n\s*limpia y renovable" }}',
     '{{ experiencias.exp1_descripcion|default:"Aprende cómo generamos energía limpia y renovable" }}'),
    
    # exp2_icono
    (r'<i class="bi {{ experiencias\.exp2_icono\|default:\'bi-tree-fill\' }}"\r?\n\s*style="font-size: 3\.5rem; color: #22c55e;"></i>',
     '<i class="bi {{ experiencias.exp2_icono|default:\'bi-tree-fill\' }}" style="font-size: 3.5rem; color: #22c55e;"></i>'),
    
    # exp2_descripcion
    (r'{{ experiencias\.exp2_descripcion\|default:"Descubre la flora y fauna del\r?\n\s*Parque Angostura" }}',
     '{{ experiencias.exp2_descripcion|default:"Descubre la flora y fauna del Parque Angostura" }}'),
    
    # exp3_icono
    (r'<i class="bi {{ experiencias\.exp3_icono\|default:\'bi-award-fill\' }}"\r?\n\s*style="font-size: 3\.5rem; color: var\(--colbun-accent\);"></i>',
     '<i class="bi {{ experiencias.exp3_icono|default:\'bi-award-fill\' }}" style="font-size: 3.5rem; color: var(--colbun-accent);"></i>'),
    
    # exp3_descripcion
    (r'{{ experiencias\.exp3_descripcion\|default:"Nuestro compromiso con el medio\r?\n\s*ambiente" }}',
     '{{ experiencias.exp3_descripcion|default:"Nuestro compromiso con el medio ambiente" }}'),
    
    # exp4_icono
    (r'<i class="bi {{ experiencias\.exp4_icono\|default:\'bi-camera-fill\' }}"\r?\n\s*style="font-size: 3\.5rem; color: #ec4899;"></i>',
     '<i class="bi {{ experiencias.exp4_icono|default:\'bi-camera-fill\' }}" style="font-size: 3.5rem; color: #ec4899;"></i>'),
    
    # exp4_descripcion
    (r'{{ experiencias\.exp4_descripcion\|default:"Paisajes únicos para capturar\r?\n\s*momentos especiales" }}',
     '{{ experiencias.exp4_descripcion|default:"Paisajes únicos para capturar momentos especiales" }}'),
    
    # cta_titulo
    (r'<h2 class="display-5 fw-bold mb-4">{{ cta\.cta_titulo\|default:"¿Listo para una Experiencia Única\?" }}\r?\n\s*</h2>',
     '<h2 class="display-5 fw-bold mb-4">{{ cta.cta_titulo|default:"¿Listo para una Experiencia Única?" }}</h2>'),
    
    # cta_descripcion
    (r'{{ cta\.cta_descripcion\|default:"Únete a nosotros en un recorrido educativo e inspirador por la\r?\n\s*energía limpia y la naturaleza\." }}',
     '{{ cta.cta_descripcion|default:"Únete a nosotros en un recorrido educativo e inspirador por la energía limpia y la naturaleza." }}'),
    
    # footer_subtitulo
    (r'{{ footer_seccion\.footer_subtitulo\|default:"Parque Angostura - Central\r?\n\s*Hidroeléctrica" }}',
     '{{ footer_seccion.footer_subtitulo|default:"Parque Angostura - Central Hidroeléctrica" }}'),
    
    # footer_email
    (r'{{ footer_seccion\.footer_email\|default:"contacto@colbun\.cl"\r?\n\s*}}',
     '{{ footer_seccion.footer_email|default:"contacto@colbun.cl" }}'),
    
    # footer_telefono
    (r'{{ footer_seccion\.footer_telefono\|default:"\+56 12 345 6789"\r?\n\s*}}',
     '{{ footer_seccion.footer_telefono|default:"+56 12 345 6789" }}'),
    
    # footer_direccion
    (r'{{ footer_seccion\.footer_direccion\|default:"Quilaco-Santa\r?\n\s*Bárbara, Chile" }}',
     '{{ footer_seccion.footer_direccion|default:"Quilaco-Santa Bárbara, Chile" }}'),
]

# Apply all replacements
for pattern, replacement in replacements:
    content = re.sub(pattern, replacement, content, flags=re.MULTILINE)

# Write back
with open(r'c:\Users\rober\Desktop\Ultima versi0on\colbunproject\templates\portal\inicio.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("File fixed successfully!")
print("Applied", len(replacements), "replacements")
