from flask import Flask, render_template, request, send_file
import pandas as pd
import tempfile
import os


from app.file_reader import FileReader
from app.salary_calculator import SalaryCalculator
from app.report_writer import ReportWriter


app = Flask(__name__)


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/process', methods=['POST'])
def process():
    uploaded_file = request.files['file']
    percent = float(request.form['percent'])
    
    
    reader = FileReader(uploaded_file)
    df = reader.read()
    
    
    calculator = SalaryCalculator(df, percent)
    result_df = calculator.calculate()
    
    
    writer = ReportWriter(result_df)
    
    
    temp_path = tempfile.mktemp(suffix='.xlsx')
    writer.save(temp_path)
    
    
    return send_file(temp_path, as_attachment=True, download_name='report.xlsx')


if __name__ == '__main__':
    app.run(debug=True)