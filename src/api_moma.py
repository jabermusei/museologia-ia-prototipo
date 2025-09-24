# src/api_moma.py
import requests

def criar_exposicao_personalizada(interesses, limit=3):
    """Busca obras de arte na API do MoMA com base nos interesses do utilizador."""
    api_base_url = "https://collectionapi.metmuseum.org/public/collection/v1/" # API do MoMA requer autenticação complexa, usaremos a do MET para este exemplo público
    
    query_string = "+".join(interesses.values())
    search_endpoint = f"{api_base_url}search?q={query_string}&isHighlight=true"
    
    print(f"--- Buscando na API com a query: '{query_string}' ---")
    
    try:
        response = requests.get(search_endpoint)
        response.raise_for_status()
        search_results = response.json()

        if not search_results or search_results.get('total', 0) == 0:
            print("Nenhuma obra encontrada com estes critérios.")
            return []

        object_ids = search_results.get('objectIDs', [])[:limit]
        
        exposicao_virtual = []
        for obj_id in object_ids:
            object_endpoint = f"{api_base_url}objects/{obj_id}"
            obj_response = requests.get(object_endpoint)
            obj_response.raise_for_status()
            artwork_data = obj_response.json()
            exposicao_virtual.append(artwork_data)
            print(f"  - Obra '{artwork_data.get('title')}' recuperada.")
        
        return exposicao_virtual

    except requests.exceptions.RequestException as e:
        print(f"Ocorreu um erro durante a busca na API: {e}")
        return None