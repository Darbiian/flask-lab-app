from db import db

class Variant(db.Model):
    __tablename__ = "variants"

    id = db.Column(db.Integer, primary_key=True)
    lab_number = db.Column(db.Integer, nullable=False)
    variant_number = db.Column(db.Integer, nullable=False)
    matrix = db.Column(db.Text, nullable=False)

    __table_args__ = (
        db.UniqueConstraint("lab_number", "variant_number"),
    )