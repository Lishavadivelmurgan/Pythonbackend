from flask import Flask
app=Flask(__name__)
@app.route("/134")
def hello():
    return"NOT EASY"
if __name__=="__main__":
 app.run(debug=True,port=50008)
    