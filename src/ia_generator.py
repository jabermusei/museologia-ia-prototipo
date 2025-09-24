# src/ia_generator.py

def gerar_descricao_para_exposicao(lista_obras):
    """Simula a geração de descrições para uma lista de obras."""
    # IMPORTANTE: A implementação real aqui faria uma chamada a uma API de IA (Google Gemini, OpenAI, etc.)
    # Para este protótipo, vamos usar descrições pré-definidas para as obras que sabemos que a API irá encontrar.
    
    descricoes_exemplo = {
        "The Starry Night": "Obra: A Noite Estrelada, de Vincent van Gogh. O céu noturno é um turbilhão de azuis e amarelos, com uma lua crescente e estrelas que brilham como sóis. Abaixo, uma vila tranquila dorme, contrastando com a energia cósmica acima, enquanto um cipreste escuro se ergue como uma chama, conectando a terra e o céu.",
        "The Persistence of Memory": "Obra: A Persistência da Memória, de Salvador Dalí. Uma paisagem onírica e desolada onde relógios moles derretem sobre vários objetos, incluindo o perfil adormecido do próprio artista. A obra explora a relatividade do tempo e da memória num cenário de sonho."
    }
    
    for obra in lista_obras:
        titulo_obra = obra.get("title")
        if titulo_obra in descricoes_exemplo:
            obra['accessible_description'] = descricoes_exemplo[titulo_obra]
        else:
            obra['accessible_description'] = f"Descrição gerada por IA para a obra '{titulo_obra}': [Texto detalhado aqui]."
            
    return lista_obras