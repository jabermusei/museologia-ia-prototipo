# src/main.py

from api_moma import criar_exposicao_personalizada
from ia_generator import gerar_descricao_para_exposicao
from web_generator import gerar_pagina_html_exposicao

def main():
    perfil = {
        "artist": "Vincent van Gogh",
        "theme": "Starry Night"
    }

    exposicao_base = criar_exposicao_personalizada(perfil, limit=1)

    if exposicao_base:
        exposicao_aumentada = gerar_descricao_para_exposicao(exposicao_base)
        gerar_pagina_html_exposicao(exposicao_aumentada, perfil)

if __name__ == "__main__":
    main()