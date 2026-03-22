from flask import Flask, render_template, request
from astar import astar
from adaptive_astar import adaptive_astar, manhattan, ml_heuristic

app = Flask(__name__)

def is_solvable(state):
    inv = 0
    for i in range(8):
        for j in range(i+1, 9):
            if state[i] != 0 and state[j] != 0 and state[i] > state[j]:
                inv += 1
    return inv % 2 == 0

@app.route("/", methods=["GET", "POST"])
def index():
    result = None

    if request.method == "POST":
        try:
            start = list(map(int, request.form["state"].split()))

            if len(start) != 9 or sorted(start) != list(range(9)):
                result = "Invalid input"
            elif not is_solvable(start):
                result = "Puzzle is not solvable"
            else:
                path1, nodes1 = astar(start)
                path2, nodes2 = adaptive_astar(start)

                result = {
                    "normal_steps": len(path1)-1,
                    "adaptive_steps": len(path2)-1,
                    "normal_nodes": nodes1,
                    "adaptive_nodes": nodes2,
                    "manhattan": manhattan(start),
                    "ml": ml_heuristic(start),
                    "path1": path1,
                    "path2": path2
                }

        except:
            result = "Invalid input format"

    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)