from flask import Flask, render_template, request

app = Flask(__name__)

# Calcul du déterminant (récursif)
def determinant(matrix):
    n = len(matrix)
    if n == 1:
        return matrix[0][0]
    if n == 2:
        return matrix[0][0]*matrix[1][1] - matrix[0][1]*matrix[1][0]
    det = 0
    for j in range(n):
        sub_matrix = [row[:j] + row[j+1:] for row in matrix[1:]]
        det += (-1)**j * matrix[0][j] * determinant(sub_matrix)
    return det

# Calcul de la matrice des cofacteurs
def cofactor_matrix(matrix):
    n = len(matrix)
    cofactors = []
    for i in range(n):
        cofactor_row = []
        for j in range(n):
            sub_matrix = [row[:j] + row[j+1:] for k, row in enumerate(matrix) if k != i]
            minor = determinant(sub_matrix)
            cofactor_row.append(((-1) ** (i + j)) * minor)
        cofactors.append(cofactor_row)
    return cofactors

# Transposée d'une matrice
def transpose(matrix):
    return [list(row) for row in zip(*matrix)]

# Calcul de l'inverse (si possible)
def inverse_matrix(matrix):
    det = determinant(matrix)
    if det == 0:
        return None
    cof = cofactor_matrix(matrix)
    adj = transpose(cof)
    inv = [[adj[i][j] / det for j in range(len(matrix))] for i in range(len(matrix))]
    return inv

@app.route("/", methods=["GET", "POST"])
def index():
    n = None
    result = None
    message = None

    if request.method == "POST":
        if "validate_size" in request.form:
            n = int(request.form.get("size"))
            # Permet d'afficher la grille vide immédiatement
            return render_template("inverse.html", n=n)
        elif "calculate" in request.form:
            n = int(request.form.get("n"))
            matrix = []

            # Vérifie si l'utilisateur a utilisé le textarea
            raw_matrix = request.form.get("matrix_textarea", "").strip()

            if raw_matrix:
                # Lecture depuis le textarea
                lines = raw_matrix.splitlines()
                matrix = [list(map(float, line.split())) for line in lines if line.strip()]
            else:
                # Lecture depuis les inputs classiques
                for i in range(n):
                    row = []
                    for j in range(n):
                        value = request.form.get(f"cell-{i}-{j}", 0)
                        row.append(float(value))
                    matrix.append(row)
            inv = inverse_matrix(matrix)
            if inv is None:
                message = "La matrice n'est pas inversible (déterminant = 0)."
            else:
                result = inv
                message = "La matrice est inversible."

    return render_template("inverse.html", n=n, result=result, message=message)


if __name__ == "__main__":
    app.run(debug=True)
