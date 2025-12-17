with open(r'c:\Users\rober\Desktop\Ultima versi0on\colbunproject\templates\portal\inicio.html', 'rb') as f:
    content = f.read()
    idx = content.find(b'hero-description')
    snippet = content[idx:idx+500]
    
    with open('file_check.txt', 'w', encoding='utf-8') as out:
        out.write(snippet.decode('utf-8', errors='ignore'))
        
print("Snippet saved to file_check.txt")
