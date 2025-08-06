from flask import Flask, request, jsonify
import hashlib

app = Flask(__name__)

VERIFICATION_TOKEN = "TrueNorthSingles-FFPriceSync-2025-abcdef0123456789abcdef01234567"
ENDPOINT_URL = "https://<your-final-render-url>"  # You’ll update this after deploying

@app.route("/", methods=["GET", "POST"])
def handle_ebay_notification():
    print(f"Incoming request URL: {request.url}")
    challenge_code = request.args.get("challenge_code")
    if challenge_code:
        print(f"Received eBay challenge code: {challenge_code}")
        combined = challenge_code + VERIFICATION_TOKEN + ENDPOINT_URL
        challenge_response = hashlib.sha256(combined.encode("utf-8")).hexdigest()
        return jsonify({"challengeResponse": challenge_response}), 200

    if request.method == "POST":
        print("Received deletion notification:", request.json)
        return "", 200

    return "OK", 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
