from flask import Flask,render_template,request,redirect
import json
app =Flask(__name__)
def load_notes():
    try:
        with open ("notes.json","r") as file:
            return json.load(file)
    except:
        return []
def save_notes(notes):
    with open("notes.json", "w") as file:
        json.dump(notes, file)


notes = load_notes()
@app.route("/", methods=["GET", "POST"])
def home():
    global notes

    if request.method == "POST":
        note = request.form["note"]
        notes.append(note)
        save_notes(notes)

    return render_template("index.html", notes=notes)
@app.route("/delete/<int:index>")
def delete_note(index):
    global notes

    if 0 <= index < len(notes):
        notes.pop(index)
        save_notes(notes)

    return redirect("/")
if __name__ == "__main__":
    app.run(debug=True)