from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

animals = [
    {"id": 1, "name": "Беяз", "kind": "Кот", "age": 3},
    {"id": 2, "name": "Селестия", "kind": "Собака", "age": 11},
    {"id": 3, "name": "Рыжик", "kind": "Белка", "age": 1},
    {"id": 4, "name": "Тыква", "kind": "Кошка", "age": 9}
]
next_id = 4


@app.route("/")
def index():
    search = request.args.get("search", "").lower()
    if search:
        result = []
        for a in animals:
            if search in a["name"].lower():
                result.append(a)
    else:
        result = animals

    return render_template("index.html", animals=result)


@app.route("/add", methods=["GET", "POST"])
def add():
    global next_id
    if request.method == "POST":
        new_animal = {
            "id": next_id,
            "name": request.form["name"],
            "kind": request.form["kind"],
            "age": int(request.form["age"])
        }
        animals.append(new_animal)
        next_id += 1
        return redirect(url_for("index"))

    return render_template("add.html")


@app.route("/edit/<int:id>", methods=["GET", "POST"])
def edit(id):
    animal = None
    for a in animals:
        if a["id"] == id:
            animal = a
            break

    if animal is None:
        return "Не найдено", 404

    if request.method == "POST":
        animal["name"] = request.form["name"]
        animal["kind"] = request.form["kind"]
        animal["age"] = int(request.form["age"])
        return redirect(url_for("index"))

    return render_template("edit.html", animal=animal)


@app.route("/delete/<int:id>")
def delete(id):
    global animals
    animals = [a for a in animals if a["id"] != id]
    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(debug=True)