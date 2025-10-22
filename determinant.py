from flask import Flask, render_template, request

app = Flask(__name__)

# Fonction récursive pour le déterminant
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


@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    conclusion = None
    n = None
    matrix = []

    # Étape 1 : Choix de la taille de la matrice
    if request.method == "POST":
        if "validate_size" in request.form:  # bouton OK
            n = int(request.form.get("size"))

        elif "calculate" in request.form:  # bouton Calculer
            n = int(request.form.get("n"))
            for i in range(n):
                row = []
                for j in range(n):
                    value = request.form.get(f"cell-{i}-{j}", 0)
                    row.append(float(value))
                matrix.append(row)
            result = determinant(matrix)

            # Conclusion
            if result == 0:
                conclusion = "La matrice est non inversible (déterminant = 0)"
            else:
                conclusion = f"La matrice est inversible (déterminant = {result})"

    return render_template("determinant.html", n=n, result=result, conclusion=conclusion)


if __name__ == "__main__":
    app.run(debug=True)
