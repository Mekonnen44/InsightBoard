# InsightBoard

InsightBoard is a powerful data visualization tool that allows users to upload, process, and analyze data in various formats, and visualize the results in charts.

## Features

- File upload (CSV, JSON)
- Data parsing and processing
- Visualization using Recharts
- Filtering and sorting data
- Exporting reports to PDF and CSV
- Responsive design with Tailwind CSS

## Setup Guide

### Backend Setup (Flask)
1. Ensure you have Python and PostgreSQL installed on your system.
2. Set up a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows use `venv\Scripts\activate`
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Set up the PostgreSQL database using `database_setup.sql`.
5. Run the Flask app:
   ```bash
   flask run
   ```

### Frontend Setup (Next.js)
1. Navigate into the `frontend` directory:
   ```bash
   cd frontend
   ```
2. Install Node.js dependencies:
   ```bash
   npm install
   ```
3. Run the Next.js development server:
   ```bash
   npm run dev
   ```

### Environment Variables
- Ensure necessary environment variables for database connection are set as expected. Refer to `config.py` for details.

## Usage
- Access the application in your browser at `http://localhost:3000`.
- Upload data files, apply filters, and visualize the result in charts.

## Contributing
Contributions are welcome. Please open an issue or pull request!

## License
This project is licensed under the MIT License.
