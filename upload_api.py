from flask import request, jsonify
from app import app, db
from models import UploadedFile, Dataset
import pandas as pd
import io

@app.route('/upload', methods=['POST'])
def upload_file():
    if 'file' not in request.files:
        return jsonify({'error': 'No file part'}), 400

    file = request.files['file']
    if file.filename == '':
        return jsonify({'error': 'No file selected'}), 400

    if allowed_file(file.filename):
        dataset_name = request.form.get('dataset_name', 'default')
        dataset = Dataset.query.filter_by(name=dataset_name).first()
        if not dataset:
            dataset = Dataset(name=dataset_name)
            db.session.add(dataset)
            db.session.commit()
        
        file_data = file.read()
        if file.filename.endswith('.csv'):
            df = pd.read_csv(io.BytesIO(file_data))
        elif file.filename.endswith('.json'):
            df = pd.read_json(io.BytesIO(file_data))
        else:
            return jsonify({'error': 'Unsupported file type'}), 400

        uploaded_file = UploadedFile(filename=file.filename, data=file_data, dataset_id=dataset.id)
        db.session.add(uploaded_file)
        db.session.commit()
        
        return jsonify({'message': 'File successfully uploaded'}), 201
    else:
        return jsonify({'error': 'Invalid file type'}), 400

def allowed_file(filename):
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in ['csv', 'json']