from flask import Flask
app=Flask(__name__)
@app.route('/home')
def home():
    return"my Home"
@app.route('/NIPPE')
def NIPPE():
    return"class"
@ app.route('/social')
def social():
    return'''
<h2>links:</h2>
<ol type="a">
<li><a href="https://www.facebook.com"target="-blank">Facebook</a></li>
<li><a href="https://www.twitter.com"target="-blank">Twitter</a></li>
<li><a href="https://www.instgram.com"target="-blank">Instagram</a></li>
<li><a href="https://www.linkedin.com"target="-blank">linkedin</a></li>
<li><a href="https://www.youtube.com"target="-blank">Youtube</a></li>
</ol>
<img src="https://www.shutterstock.com/image-vector/vector-cute-baby-panda-cartoon-600nw-2427356853.jpg"alt=social media image width=250 length=250/>
'''
if __name__=='__main__':
    app.run(debug=True)