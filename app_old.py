from flask import Flask, request

app = Flask(__name__)

@app.route("/power")
def power():
    num = int(request.args.get("num"))
    power = int(request.args.get("power"))

    return {
        "operation": "Power",
        "number": num,
        "power": power,
        "result": num ** power
    }

app.run(host="0.0.0.0", port=5000, debug=True)
