from flask import Flask,request,render_template
import pandas
import numpy
import pickle
import keras

app=Flask(__name__)
model=keras.models.load_model('model.h5')
scaler=pickle.load(open('scaler.pkl','rb'))

#routs
@app.route('/')
def index():
    return render_template('index.html')

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/doc')
def about():
    return render_template('doc.html')

@app.route('/ann')
def about():
    return render_template('ann.html')

#python main function
if __name__=='__main__':
    app.run(debug=True)
