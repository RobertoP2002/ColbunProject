import requests

try:
    r = requests.get('http://127.0.0.1:8000/colbun/')
    content = r.text
    
    # Write full output to file
    with open('portal_output.txt', 'w', encoding='utf-8') as f:
        f.write(f'Status: {r.status_code}\n')
        f.write(f'Tiene variables sin renderizar: {"{{" in content}\n\n')
        
        if '{{' in content:
            idx = content.find('{{')
            f.write('Primera variable sin renderizar:\n')
            f.write(content[max(0, idx-50):idx+150])
            f.write('\n\n')
        else:
            f.write('¡ÉXITO! No hay variables sin renderizar.\n\n')
            
        # Show hero section
        idx = content.find('hero-description')
        if idx > 0:
            f.write('Contenido cerca de hero-description:\n')
            f.write(content[max(0, idx-100):idx+400])
            
    print('Resultado guardado en portal_output.txt')
            
except Exception as e:
    print('Error:', str(e))
