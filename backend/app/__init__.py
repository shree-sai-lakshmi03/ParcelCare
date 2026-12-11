from flask import Flask

def create_app():
    app=Flask(__name__)

    @app.route("/api/health", methods=["GET"])
    def health_check():
        return{
            "status":"success",
            "message": "backend is running!"
        },200

    return app
