import pandas as pd
import io

class ReportExporter:
    @staticmethod
    def export_to_csv(data):
        df = pd.DataFrame(data)
        return df.to_csv(index=False)

    @staticmethod
    def export_to_pdf(data):
        from reportlab.lib.pagesizes import letter
        from reportlab.pdfgen import canvas

        buffer = io.BytesIO()
        p = canvas.Canvas(buffer, pagesize=letter)

        p.drawString(100, 750, 'Report')
        p.drawString(100, 725, str(data))
        p.save()

        buffer.seek(0)
        return buffer
