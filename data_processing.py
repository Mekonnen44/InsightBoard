from models import UploadedFile
import pandas as pd

class DataProcessor:
    @staticmethod
    def process_file(file_id):
        # Retrieve the file by ID
        uploaded_file = UploadedFile.query.get(file_id)
        if not uploaded_file:
            return {'error': 'File not found'}

        # Load data into a pandas DataFrame
        if uploaded_file.filename.endswith('.csv'):
            df = pd.read_csv(pd.io.common.BytesIO(uploaded_file.data))
        elif uploaded_file.filename.endswith('.json'):
            df = pd.read_json(pd.io.common.BytesIO(uploaded_file.data))
        else:
            return {'error': 'Unsupported file type'}

        # Analyze data
        column_info = {}
        for column in df.columns:
            if pd.api.types.is_numeric_dtype(df[column]):
                column_info[column] = 'numeric'
            else:
                column_info[column] = 'categorical'

        # Prepare chart-ready data
        chart_data = {'columns': df.columns.tolist(), 'types': column_info}

        return {'chart_data': chart_data}