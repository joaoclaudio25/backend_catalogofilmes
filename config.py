class Config:
    SQLALCHEMY_DATABASE_URI = "sqlite:///movies.db"
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # chave da OMDb usada pelo backend (não fica exposta no front)
    OMDB_API_KEY = "7baf41a"
