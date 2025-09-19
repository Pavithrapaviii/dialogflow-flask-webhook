import os
from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route("/webhook", methods=["POST"])
def webhook():
    req = request.get_json(silent=True, force=True) or {}
    query_result = req.get("queryResult", {})
    intent = query_result.get("intent", {}).get("displayName")
    parameters = query_result.get("parameters", {})

    response_text = "I didn’t quite get that. Can you say it again?"

    if intent == "YourIntentName":
        name = parameters.get("name") or "there"
        response_text = f"Hello {name}, this is a webhook response from Flask!"

    return jsonify({"fulfillmentText": response_text})

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=True)
