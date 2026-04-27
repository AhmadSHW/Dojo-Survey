from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def index():
	return render_template("index.html")

@app.route('/result', methods=['POST'])
def create_user():
	print(request.form)
	name = request.form['name']
	location = request.form['location']
	language = request.form['language']
	gender = request.form.get('gender')
	experience = request.form.getlist('experience')
	comment = request.form['comment']

	return render_template("result.html", name=name, location=location, language=language, gender=gender, experience=experience, comment=comment)


if __name__ == "__main__":
  app.run(debug=True)