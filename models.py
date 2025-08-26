from flask_sqlalchemy import SQLAlchemy
from datetime import datetime, timezone

db = SQLAlchemy()

def now_utc():
    return datetime.now(timezone.utc)

class ShortURL(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    url = db.Column(db.String(500), nullable=False)
    short_code = db.Column(db.String(10), unique=True, nullable=False)
    created_at = db.Column(db.DateTime(timezone=True), default=now_utc)
    updated_at = db.Column(db.DateTime(timezone=True), default=now_utc, onupdate=now_utc)
    access_count =db.Column(db.Integer , default=0)

    def to_dict(self):
        # ISO 8601 with trailing Z
        def ts(d): return d.isoformat().replace("+00:00", "Z")
        return {
            "id": str(self.id),
            "url": self.url,
            "shortCode": self.short_code,
            "createdAT": ts(self.created_at),
            "updatedAT": ts(self.updated_at),
            "accessCount": self.access_count
        }