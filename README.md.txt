# Protótipo: Cocriação Humano-IA na Museologia Digital

Este repositório contém o código-fonte e os artefactos do projeto de investigação detalhado no artigo "Cocriação Humano-IA na Museologia Digital: Um Protótipo para Exposições Personalizadas e Acessíveis".

## Resumo

O projeto explora como a Inteligência Artificial pode ser usada para criar experiências museológicas personalizadas e acessíveis. O protótipo utiliza uma API de museu (MET) para buscar obras de arte com base nos interesses do utilizador e, em seguida, usa IA Generativa para criar descrições textuais ricas para cada obra, promovendo a inclusão.

## Como Executar

1.  **Clone o repositório:**
    `git clone [URL_DO_SEU_REPOSITORIO]`

2.  **Navegue para a pasta do projeto:**
    `cd museologia-ia-prototipo`

3.  **Instale as dependências:**
    `pip install -r src/requirements.txt`

4.  **Execute o script principal:**
    `python src/main.py`

5.  **Veja o resultado:**
    Abra o ficheiro `minha_exposicao_virtual.html` que será criado na pasta principal.

## Nota sobre a IA

A função `ia_generator.py` neste protótipo está a *simular* a resposta de uma IA para garantir a sua execução sem a necessidade de uma chave de API. Para uma implementação real, o código deve ser modificado para incluir uma chamada a uma API de IA generativa, como a do Google Gemini ou OpenAI. O prompt utilizado para essa geração está documentado na pasta `/prompts`.