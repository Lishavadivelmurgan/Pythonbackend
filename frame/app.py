from flask import Flask,render_template,request
app=Flask(__name__)

@ app.route("/")
def call():
    return render_template("index.html")

@ app.route("/social")
def social():
    return render_template("social.html")

@ app.route("/about")
def home():
    return render_template("about.html")

@ app.route("/contact")
def contact():
    return render_template("contact.html")

@app.route('/submit',methods = ['POST'])
def submit():
    name = request.form['username']
    message = request.form['message']
    return f"<h2>Thanks,{name}!</h2><p>bye:{message}</p>"
'''

@app.route('/submit',methods = ['GET'])
def submit():
    name = request.args.get('username')
    message = request.args.get('message')
    return f"<h2>Thanks,{name}!</h2><p>bye:{message}</p>"
'''

if __name__ =='__main__':
    app.run(debug = True,port = 5001)






