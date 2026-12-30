import time

from flask import Flask, jsonify, redirect, request, send_from_directory

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 4096
WAN_DELAY_SECONDS = 2


@app.get("/")
def index():
    return redirect("/client_task2.html")


@app.get("/client_task1.html")
@app.get("/client_task2.html")
def demo():
    return send_from_directory(app.root_path, request.path.lstrip("/"))


@app.errorhandler(413)
def payload_too_large(_error):
    return jsonify(status="error", message="Dữ liệu vượt quá 4096 byte."), 413


@app.post("/register")
def register():
    # Mô phỏng tổng độ trễ của một vòng gửi và nhận qua WAN.
    time.sleep(WAN_DELAY_SECONDS)

    if not request.is_json:
        return jsonify(status="error", message="Yêu cầu nội dung JSON."), 415

    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return jsonify(status="error", message="Dữ liệu phải là một đối tượng JSON."), 400

    username = data.get("username")
    password = data.get("password")

    if not isinstance(username, str) or len(username) < 5:
        return jsonify(status="error", message="Username phải có ít nhất 5 ký tự."), 400
    if not isinstance(password, str) or len(password) < 8:
        return jsonify(status="error", message="Password phải có ít nhất 8 ký tự."), 400

    return jsonify(status="success", message="Dữ liệu đăng ký hợp lệ."), 200


if __name__ == "__main__":
    app.run(port=5000)
