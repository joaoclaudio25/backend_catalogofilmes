# MVP - Catálogo de Filmes
## README 📘

Um projeto para elaborar um catálogo de filmes assistidos, avaliá-los e futuramente recomendar/receber recomendações de pessoas com gostos similares.

Neste MVP estamos disponibilizando as seguintes funcionalidades:
* Filtros de filmes no catálogo
* Ordenação de filmes no catálogo
* Lista de filmes assistidos, não assistidos e todos
* Controle dos filmes assistidos e avaliações

# Arquitetura do Projeto 🏗️

Backend do Projeto de Catálogo de Filmes 

└── backend/

  │ ├── index.html
│   ├── style.css
│   ├── api.js
│   ├── main.js
│   ├── catalog_ui.js
│   └── search_ui.js


# Tecnologias Utilizadas

*	HTML5
*	CSS3
*	Bootstrap 5
*	JavaScript
*	Fetch API

#### ⚙️ Como rodar o frontend

Basta abrir o arquivo:
frontend/index.html
em qualquer navegador moderno.

📌 IMPORTANTE: O Servidor precisa estar disponível na porta através do backend para que as requisições funcionem.

### 🧠 Regras de Negócio
* Filme marcado como assistido → nota pessoal é obrigatória
* Filme marcado como não assistido → nota pessoal é automaticamente removida
* Backend impede adicionar filmes duplicados (mesmo título)

## Observações
A solução usa uma API pública e no código estamos utilizando a API_KEY do autor. Não quis encapsular isso, pois exigiria que o professor criasse uma API_KEY para utilizar a solução.