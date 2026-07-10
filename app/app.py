from datetime import datetime, timezone

from flask import Flask, jsonify, request
from werkzeug.serving import WSGIRequestHandler

app = Flask(__name__)

APP_VERSION = "1.0.1"
BANK_NAME = "NovaPay Digital Bank"


# ============================================================
# SECURE DEVELOPMENT SERVER HEADER
# ============================================================

class SecureRequestHandler(WSGIRequestHandler):
    """Avoid exposing Werkzeug and Python version information."""

    server_version = "NovaPay"
    sys_version = ""


# ============================================================
# SECURITY HEADERS
# ============================================================

@app.after_request
def add_security_headers(response):
    """
    Add baseline security headers to every response.

    These headers help address common DAST findings such as
    MIME-type sniffing, cross-origin access, clickjacking,
    information leakage, and cacheable API responses.
    """

    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["X-Frame-Options"] = "DENY"
    response.headers["Cross-Origin-Resource-Policy"] = "same-origin"
    response.headers["Referrer-Policy"] = "no-referrer"
    response.headers["Content-Security-Policy"] = (
        "default-src 'none'; frame-ancestors 'none'"
    )

    response.headers["Cache-Control"] = (
        "no-store, no-cache, must-revalidate, private, max-age=0"
    )
    response.headers["Pragma"] = "no-cache"
    response.headers["Expires"] = "0"

    # Enable HSTS only when the application is served over HTTPS.
    if request.is_secure:
        response.headers["Strict-Transport-Security"] = (
            "max-age=31536000; includeSubDomains"
        )

    return response


# ============================================================
# HOME ENDPOINT
# ============================================================

@app.route("/")
def home():
    return jsonify({
        "bank": BANK_NAME,
        "service": "NovaPay Banking API",
        "status": "running",
        "version": APP_VERSION,
        "message": "Zero-downtime CI/CD demo application is live"
    }), 200


# ============================================================
# HEALTH CHECK ENDPOINT
# ============================================================

@app.route("/health")
def health_check():
    return jsonify({
        "status": "healthy",
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "version": APP_VERSION
    }), 200


# ============================================================
# READINESS CHECK ENDPOINT
# ============================================================

@app.route("/ready")
def readiness_check():
    return jsonify({
        "status": "ready",
        "database": "connected",
        "dependencies": "available"
    }), 200


# ============================================================
# ACCOUNT BALANCE ENDPOINT
# ============================================================

@app.route("/api/balance/<account_id>")
def get_balance(account_id):
    return jsonify({
        "account_id": account_id,
        "currency": "INR",
        "available_balance": 25000.75,
        "ledger_balance": 25000.75,
        "status": "active"
    }), 200


# ============================================================
# MONEY TRANSFER ENDPOINT
# ============================================================

@app.route("/api/transfer", methods=["POST"])
def transfer_money():
    data = request.get_json(silent=True)

    if not data:
        return jsonify({
            "error": "Request body is required"
        }), 400

    required_fields = [
        "from_account",
        "to_account",
        "amount"
    ]

    for field in required_fields:
        if field not in data:
            return jsonify({
                "error": f"{field} is required"
            }), 400

    if not isinstance(data["amount"], (int, float)):
        return jsonify({
            "error": "Amount must be a number"
        }), 400

    if data["amount"] <= 0:
        return jsonify({
            "error": "Amount must be greater than zero"
        }), 400

    return jsonify({
        "transaction_id": "TXN-NOVAPAY-1001",
        "from_account": data["from_account"],
        "to_account": data["to_account"],
        "amount": data["amount"],
        "currency": "INR",
        "status": "success",
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "message": "Transfer completed successfully"
    }), 201


# ============================================================
# PROMETHEUS METRICS ENDPOINT
# ============================================================

@app.route("/metrics")
def metrics():
    prometheus_metrics = """
# HELP novapay_app_status Application health status
# TYPE novapay_app_status gauge
novapay_app_status 1

# HELP novapay_deployment_version Current application version
# TYPE novapay_deployment_version gauge
novapay_deployment_version 1
""".strip()

    return prometheus_metrics, 200, {
        "Content-Type": "text/plain; charset=utf-8"
    }


# ============================================================
# ERROR HANDLERS
# ============================================================

@app.errorhandler(404)
def page_not_found(error):
    return jsonify({
        "error": "Resource not found",
        "status": 404
    }), 404


@app.errorhandler(405)
def method_not_allowed(error):
    return jsonify({
        "error": "Method not allowed",
        "status": 405
    }), 405


@app.errorhandler(500)
def internal_server_error(error):
    return jsonify({
        "error": "Internal server error",
        "status": 500
    }), 500


# ============================================================
# APPLICATION START
# ============================================================

if __name__ == "__main__":
    print("=" * 60)
    print("          NOVAPAY DIGITAL BANK")
    print("     ZERO-DOWNTIME CI/CD DEMO APPLICATION")
    print("=" * 60)
    print()
    print("Application Version:", APP_VERSION)
    print("Server Address: http://127.0.0.1:5000")
    print()
    print("Available Endpoints:")
    print("GET  /")
    print("GET  /health")
    print("GET  /ready")
    print("GET  /api/balance/<account_id>")
    print("POST /api/transfer")
    print("GET  /metrics")
    print()
    print("=" * 60)

    app.run(
        host="0.0.0.0",  # nosec B104 
        port=5000,
        debug=False,
        request_handler=SecureRequestHandler
    )