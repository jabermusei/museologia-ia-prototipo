# src/web_generator.py

def gerar_pagina_html_exposicao(lista_obras, perfil_usuario):
    """Gera um ficheiro HTML a partir da lista de obras curadas e aumentadas pela IA."""
    titulo_expo = "A Arte da Sua Vida: " + " & ".join(perfil_usuario.values())
    
    html_content = f"""
    <!DOCTYPE html>
    <html lang="pt-br"><head><meta charset="UTF-8"><title>{titulo_expo}</title>
    <style>
        body {{ font-family: sans-serif; margin: 2em; background-color: #f4f4f4; }}
        h1 {{ text-align: center; color: #333; }}
        .exhibition {{ max-width: 800px; margin: auto; }}
        .artwork {{ background-color: #fff; border: 1px solid #ddd; margin-bottom: 2em; padding: 1.5em; }}
        .artwork img {{ max-width: 100%; height: auto; display: block; margin: 0 auto 1em; }}
        .artwork h2 {{ color: #444; }}
        .details {{ font-size: 0.9em; color: #666; }}
        .description {{ font-style: italic; background-color: #fafafa; padding: 1em; border-left: 3px solid #007bff; }}
    </style></head>
    <body><h1>{titulo_expo}</h1><div class="exhibition">
    """

    for obra in lista_obras:
        # A API do MET usa 'primaryImageSmall' para a imagem principal
        imagem_url = obra.get('primaryImageSmall', '')
        artista = obra.get('artistDisplayName', 'Artista Desconhecido')
        data = obra.get('objectDate', 'N/A')
        meio = obra.get('medium', 'N/A')

        html_content += f"""
            <div class="artwork">
                <h2>{obra.get('title', 'Título não encontrado')}</h2>
                <p class="details">
                    <strong>Artista:</strong> {artista}<br>
                    <strong>Data:</strong> {data}<br>
                    <strong>Técnica:</strong> {meio}
                </p>
                <img src="{imagem_url}" alt="{obra.get('title', '')}">
                <p class="description">
                    <strong>Descrição Acessível (gerada por IA):</strong><br>
                    {obra.get('accessible_description', 'Descrição não disponível.').replace('\\n', '<br>')}
                </p>
            </div>
        """

    html_content += "</div></body></html>"

    filename = "minha_exposicao_virtual.html"
    with open(filename, "w", encoding="utf-8") as f:
        f.write(html_content)
    
    print(f"\\nSUCESSO! Sua exposição foi gerada no ficheiro: '{filename}'")