class BaseRepository:
    def __init__(self, db_session, model):
        self.db = db_session
        self.model = model

    def get_all(self):
        return self.db.query(self.model).all()

    def get_by_id(self, item_id: int):
        return self.db.query(self.model).filter(self.model.id == item_id).first()

    def create(self, obj_in_data: dict):
        db_obj = self.model(**obj_in_data)
        self.db.add(db_obj)
        self.db.commit()
        self.db.refresh(db_obj)
        return db_obj

    def update(self, db_obj, obj_in_data: dict):
        for field, value in obj_in_data.items():
            setattr(db_obj, field, value)
        self.db.commit()
        self.db.refresh(db_obj)
        return db_obj

    def delete(self, db_obj):
        self.db.delete(db_obj)
        self.db.commit()