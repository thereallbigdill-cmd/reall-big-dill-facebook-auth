from flask import Flask, request

app = Flask(__name__)

@app.route("/")
def home():
    return "THE REALL BIG DILL Facebook callback server is running."

@app.route("/facebook/callback")
def facebook_callback():
    code=request.args.get("code")
    error=request.args.get("error")
    state=request.args.get("state")
    if error:
        return f"<h1>Facebook Login Failed</h1><p>{error}</p>"
    if not code:
        return "<h1>No Code Received</h1>"
    return f"""<h1>Facebook Login Successful</h1>
<p>Copy this code into your desktop app:</p>
<textarea style='width:100%;height:160px;'>{code}</textarea>
<p>State: {state}</p>"""
