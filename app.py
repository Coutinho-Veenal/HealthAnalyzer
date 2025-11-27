from flask import Flask, render_template, request
import pandas as pd
import os
from utils.graph_generator import generate_graph
import time 

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    selected_disease = None
    graph_filename = None
    version = str(int(time.time()))  

    if request.method == 'POST':
        if 'csv_file' in request.files:
            uploaded_file = request.files['csv_file']
            if uploaded_file.filename.endswith('.csv'):
                uploaded_file.save('data/health_data.csv')
        
        selected_disease = request.form['disease']
        df = pd.read_csv('data/health_data.csv')
        graph_filename = generate_graph(df, selected_disease)

    return render_template('index.html', disease=selected_disease, graph=graph_filename, config={'version': version})
if __name__ == '__main__':
    app.run(debug=True)
