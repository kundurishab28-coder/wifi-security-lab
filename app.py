
from flask import Flask, request, render_template_string
import re

app = Flask(__name__)

def password_check(p):
    score = 0
    if len(p) >= 8:
        score += 1
    if re.search(r"[A-Z]", p):
        score += 1
    if re.search(r"[a-z]", p):
        score += 1
    if re.search(r"[0-9]", p):
        score += 1
    if re.search(r"[^A-Za-z0-9]", p):
        score += 1

    if score <= 2:
        return "WEAK"
    elif score <= 4:
        return "MEDIUM"
    return "STRONG"


def wifi_check(security):
    security = security.upper()

    risks = {
        "WPA3": ("LOW", "Modern security protocol"),
        "WPA2": ("LOW", "Use a strong password"),
        "WEP": ("HIGH", "Outdated encryption"),
        "OPEN": ("HIGH", "No encryption enabled")
    }

    return risks.get(
        security,
        ("UNKNOWN", "Unrecognized security type")
    )


HTML = """
<!DOCTYPE html>
<html>
<head>
<title>WiFi Security Lab</title>
<style>
body {
 background:#101827;
 color:white;
 font-family:Arial;
 text-align:center;
 padding:30px;
}
.card {
 background:#1e293b;
 padding:25px;
 margin:25px auto;
 max-width:450px;
 border-radius:12px;
}
input, select {
 padding:12px;
 margin:10px;
 width:80%;
}
button {
 padding:12px 25px;
 background:#00c896;
 border:0;
 cursor:pointer;
}
</style>
</head>
<body>

<h1>WiFi Security Lab</h1>
<p>Software Based Security Assessment</p>

<div class="card">
<h2>Password Analyzer</h2>
<form method="POST" action="/password">
<input type="password" name="password"
placeholder="Enter test password" required>
<br>
<button>Check Password</button>
</form>
{% if password_result %}
<h3>Password Strength: {{password_result}}</h3>
{% endif %}
</div>

<div class="card">
<h2>WiFi Security Assessment</h2>
<form method="POST" action="/wifi">
<input type="text" name="network"
placeholder="Lab network name" required>
<br>
<select name="security">
<option value="WPA3">WPA3</option>
<option value="WPA2">WPA2</option>
<option value="WEP">WEP</option>
<option value="OPEN">OPEN</option>
</select>
<br>
<button>Analyze Network</button>
</form>

{% if wifi_result %}
<h3>Network: {{wifi_name}}</h3>
<h3>Risk: {{wifi_result[0]}}</h3>
<p>{{wifi_result[1]}}</p>
{% endif %}
</div>

<p>Simulation Mode | Local Security Lab</p>
</body>
</html>
"""


@app.route("/")
def home():
    return render_template_string(HTML)


@app.route("/password", methods=["POST"])
def password():
    p = request.form.get("password", "")
    result = password_check(p)
    return render_template_string(
        HTML, password_result=result
    )


@app.route("/wifi", methods=["POST"])
def wifi():
    name = request.form.get("network", "")
    security = request.form.get("security", "")
    result = wifi_check(security)

    return render_template_string(
        HTML,
        wifi_name=name,
        wifi_result=result
    )


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)


