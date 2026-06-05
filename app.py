from flask import Flask, render_template, request, session, redirect, url_for
from deep_translator import GoogleTranslator

# ✅ FIRST: app create karo
app = Flask(__name__)
app.secret_key = "123"
@app.route("/clear-history", methods=["POST"])
def clear_history():
    session["history"] = []
    session.modified = True
    return redirect("/")

# ✅ ROUTE SECOND
@app.route("/", methods=["GET", "POST"])
def home():

    translated_text = ""
    source = "auto"
    target = "en"

    if "history" not in session:
        session["history"] = []

    if request.method == "POST":

        input_text = request.form.get("text")
        source = request.form.get("source")
        target = request.form.get("target")

        if target == "auto":
            target = "en"

        try:
            translated_text = GoogleTranslator(
                source=source,
                target=target
            ).translate(input_text)

        except:
            translated_text = "Translation Error"

        session["history"].append({
            "input": input_text,
            "output": translated_text
        })

        session.modified = True

    return render_template(
    "index.html",
    translated_text=translated_text,
    history=session["history"],
    source=source,
    target=target,
    total=len(session["history"])
)

# ✅ LAST: run app
if __name__ == "__main__":
    app.run(debug=True)