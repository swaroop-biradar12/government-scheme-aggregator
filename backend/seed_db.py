from database import Base, engine, SessionLocal
import models
from seed_data import SCHEMES


def run():
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    added = 0
    for entry in SCHEMES:
        exists = db.query(models.Scheme).filter(models.Scheme.name == entry["name"]).first()
        if exists:
            continue

        elig_data = entry.pop("eligibility", None)
        scheme = models.Scheme(**entry)
        db.add(scheme)
        db.flush()  # get scheme.id before creating eligibility row

        if elig_data:
            db.add(models.Eligibility(scheme_id=scheme.id, **elig_data))

        added += 1

    db.commit()
    print(f"Added {added} new schemes. Total in DB: {db.query(models.Scheme).count()}")
    db.close()


if __name__ == "__main__":
    run()