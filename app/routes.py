def register_routes(app):

    tasks = []

    @app.route("/", methods=["GET"])
    def home():
        return {
            "application": "GitHub Actions Automation Lab",
            "status": "running"
        }

    @app.route("/health", methods=["GET"])
    def health():
        return {
            "status": "healthy"
        }, 200

    @app.route("/tasks", methods=["GET"])
    def get_tasks():
        return {
            "tasks": tasks
        }, 200

    @app.route("/tasks", methods=["POST"])
    def create_task():
        from flask import request

        data = request.get_json(silent=True) or {}

        if not data.get("title"):
            return {"error": "Task title required"}, 400

        task = {
            "id": len(tasks) + 1,
            "title": data["title"],
            "completed": False
        }

        tasks.append(task)

        return task, 201
