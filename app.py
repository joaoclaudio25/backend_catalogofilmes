from flask import Flask, request, jsonify
from flask_cors import CORS
from config import Config
from database import db
from services.movie_service import MovieService
import requests

app = Flask(__name__)
app.config.from_object(Config)

# libera CORS para o frontend rodando em outra porta/origem
CORS(app)

db.init_app(app)


# Validação/tratamento básico de erros

def validate_movie_payload(data):
    """
    Valida dados de criação/atualização de filme.
    Regra principal:
    - título obrigatório
    - se watched=True, my_rating obrigatório entre 0 e 10
    """
    errors = []

    title = (data.get("title") or "").strip()
    year = data.get("year")
    rating = data.get("rating")
    poster = data.get("poster")
    watched = bool(data.get("watched", False))
    my_rating_raw = data.get("my_rating")

# Trata my_rating (se vazio ou "null", vira None)
    my_rating = None
    if my_rating_raw not in (None, "", "null"):
        try:
            my_rating = int(my_rating_raw)
            if my_rating < 0 or my_rating > 10:
                errors.append("Avaliação pessoal deve ser entre 0 e 10.")
        except (TypeError, ValueError):
            errors.append("Avaliação pessoal deve ser um número inteiro.")

# Regras de validação principais
    if not title:
        errors.append("Título é obrigatório.")

    if watched and my_rating is None:
        errors.append("Se o filme foi marcado como assistido, a avaliação pessoal é obrigatória.")

    cleaned = {
        "title": title,
        "year": year,
        "rating": rating,
        "poster": poster,
        "watched": watched,
        "my_rating": my_rating,
    }

    return errors, cleaned


# API: busca na API Pública OMDb 

@app.get("/api/search")
def search_omdb():
    """Busca um filme na OMDb pelo título e devolve JSON simplificado."""
    title = request.args.get("title")
    if not title:
        return jsonify({"error": "Parâmetro 'title' é obrigatório."}), 400

    params = {
        "apikey": app.config["OMDB_API_KEY"],
        "t": title,
    }

    try:
        resp = requests.get("https://www.omdbapi.com/", params=params, timeout=5)
    except requests.RequestException:
        return jsonify({"error": "Erro ao conectar na OMDb."}), 502

# Verifica resposta
    data = resp.json()
    if data.get("Response") == "False":
        return jsonify({"error": data.get("Error", "Filme não encontrado.")}), 404

    movie_data = {
        "title": data.get("Title"),
        "year": data.get("Year"),
        "rating": data.get("imdbRating"),
        "poster": None if data.get("Poster") in (None, "N/A") else data.get("Poster"),
        "plot": data.get("Plot"),
    }

    return jsonify(movie_data)


# API: catálogo de filmes ----------

# Lista filmes do catálogo
@app.get("/api/movies")
def list_movies():
    movies = MovieService.get_all()
    return jsonify([m.to_dict() for m in movies])

# Cria um novo filme no catálogo
@app.post("/api/movies")
def create_movie():
    data = request.get_json(silent=True) or {}

    errors, cleaned = validate_movie_payload(data)
    if errors:
        return jsonify({"errors": errors}), 400

    #Trata erro de duplicado
    movie, err = MovieService.create(cleaned)
    if err == "duplicate":
        return jsonify({"errors": ["Esse filme já está no catálogo."]}), 400

    return jsonify(movie.to_dict()), 201

# Atualiza um filme existente no catálogo
@app.route("/api/movies/<int:movie_id>", methods=["PUT"])
def update_movie(movie_id):
    movie = MovieService.get_by_id(movie_id)
    if not movie:
        return jsonify({"error": "Filme não encontrado."}), 404

    data = request.get_json(silent=True) or {}

    # merge: se algum campo não vier, mantém o atual
    merged = {
        "title": data.get("title", movie.title),
        "year": data.get("year", movie.year),
        "rating": data.get("rating", movie.rating),
        "poster": data.get("poster", movie.poster),
        "watched": data.get("watched", movie.watched),
        "my_rating": data.get("my_rating", movie.my_rating),
    }

    errors, cleaned = validate_movie_payload(merged)
    if errors:
        return jsonify({"errors": errors}), 400

    updated = MovieService.update(movie_id, cleaned)
    return jsonify(updated.to_dict())

# Remove um filme do catálogo
@app.delete("/api/movies/<int:movie_id>")
def delete_movie(movie_id):
    ok = MovieService.delete(movie_id)
    if not ok:
        return jsonify({"error": "Filme não encontrado."}), 404
    return jsonify({"message": "Filme removido com sucesso."})


if __name__ == "__main__":
    with app.app_context():
        db.create_all()

    app.run(debug=True)
