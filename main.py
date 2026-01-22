from flask import Flask, request, jsonify

app = Flask(__name__)


@app.route("/")
def generate_evens():
    try:
        n = int(request.args.get("n", 10))

        if n < 1:
            return jsonify({"error": "n must be >= 1"}), 400

        even_numbers = [2 * i for i in range(1, n + 1)]

        return jsonify({
            "count": n,
            "even_numbers": even_numbers
        })

    except ValueError:
        return jsonify({"error": "Invalid input. Provide an integer n."}), 400


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
