import click
from flask_migrate import upgrade

from extensions import db
from models.category import Category
from models.note import Note
from sample_data import SAMPLE_CATEGORIES, SAMPLE_NOTES


def seed_database():
    """Insert sample data. Safe to run more than once."""
    # The app and the triggers expect the default category "Misc" to have id 1
    misc = db.session.get(Category, 1)
    if misc is None:
        db.session.add(Category(id=1, **SAMPLE_CATEGORIES[0]))
        db.session.flush()
    elif misc.name != SAMPLE_CATEGORIES[0]["name"]:
        raise click.ClickException(
            f"Category id 1 is '{misc.name}', expected 'Misc'. Nothing was seeded.")

    categories = {c.name: c for c in Category.query.all()}
    for data in SAMPLE_CATEGORIES:
        if data["name"] not in categories:
            categories[data["name"]] = category = Category(**data)
            db.session.add(category)
    db.session.flush()

    # Sample notes only go into an empty table, so your own notes are left alone
    added = 0
    if Note.query.first() is None:
        for data in SAMPLE_NOTES:
            db.session.add(Note(
                title=data["title"],
                description=data["description"],
                category=categories[data["category"]].id,
                updated_at=data["created_at"],
            ))
            added += 1

    db.session.commit()
    click.echo(f"Seeding done: {added} notes added.")


def register_commands(app):
    @app.cli.command("seed")
    def seed():
        """Insert the sample categories and notes."""
        seed_database()

    @app.cli.command("init-db")
    def init_db():
        """Apply all migrations, then seed."""
        upgrade()
        seed_database()
