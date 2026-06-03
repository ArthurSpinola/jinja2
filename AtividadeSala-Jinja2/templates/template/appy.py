from flask import Flask, render_template

app = Flask(__biblioteca__)

LIVROS_DB = [
    {
        "isbn": "978-8535914849",
        "titulo": "1984",
        "autor": "George Orwell",
        "ano": 1949,
        "genero": "Distopia"
    },
    {
        "isbn": "978-8595081536",
        "titulo": "O Hobbit",
        "autor": "J.R.R. Tolkien",
        "ano": 1937,
        "genero": "Fantasia"
    },
    {
        "isbn": "978-8580575392",
        "titulo": "O Homem Mais Rico da Babilônia",
        "autor": "George S. Clason",
        "ano": 1926,
        "genero": "Finanças"
    },
    {
        "isbn": "978-8532511010",
        "titulo": "Harry Potter e a Pedra Filosofal",
        "autor": "J.K. Rowling",
        "ano": 1997,
        "genero": "Fantasia"
    }
]

@app.route('/')
def index():
    return render_template('index.html', livros=LIVROS_DB)

if __name__ == '__main__':
    app.run(debug=True)

