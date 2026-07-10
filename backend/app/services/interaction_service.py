from app.models.interaction import Interaction


def create_interaction(db, data):

    interaction = Interaction(**data)

    db.add(interaction)

    db.commit()

    db.refresh(interaction)

    return interaction