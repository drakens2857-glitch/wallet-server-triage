import json

from http.server import BaseHTTPRequestHandler, HTTPServer

from controllers.wallet_controller import process_transfer
from middleware.security import validate_token


class SecureWalletAPI(BaseHTTPRequestHandler):

    def response(self, data, status=200):

        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.end_headers()

        self.wfile.write(
            json.dumps(data).encode("utf-8")
        )

    def do_POST(self):

        content_length = int(
            self.headers.get("Content-Length", 0)
        )

        body = self.rfile.read(content_length)

        try:

            payload = json.loads(
                body.decode("utf-8")
            )

        except:

            return self.response(
                {"error": "JSON inválido"},
                400
            )

        # TRANSFERENCIAS

        if self.path == "/api/v1/transactions/transfer":

            try:

                result = process_transfer(payload)

                return self.response(
                    result,
                    200
                )

            except ValueError as e:

                return self.response(
                    {"error": str(e)},
                    400
                )

            except Exception as e:

                return self.response(
                    {"error": str(e)},
                    422
                )

        # ADMIN

        elif self.path == "/api/v1/accounts/admin/bypass-status":

            if not validate_token(self.headers):

                return self.response(
                    {"error": "Unauthorized"},
                    401
                )

            return self.response(
                {"status": "AUTHORIZED"},
                200
            )

        return self.response(
            {"error": "Endpoint inválido"},
            404
        )


def run():

    server = HTTPServer(
        ("", 8500),
        SecureWalletAPI
    )

    print(
        "SecureWallet ejecutándose en puerto 8500"
    )

    server.serve_forever()


if __name__ == "__main__":
    run()