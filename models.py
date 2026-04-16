from app import db

class Dataset(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(64), index=True, unique=True)
    description = db.Column(db.String(120))

class UploadedFile(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    filename = db.Column(db.String(128), index=True)
    data = db.Column(db.LargeBinary)
    dataset_id = db.Column(db.Integer, db.ForeignKey('dataset.id'))

    dataset = db.relationship('Dataset', back_populates='files')

Dataset.files = db.relationship('UploadedFile', order_by=UploadedFile.id, back_populates='dataset')