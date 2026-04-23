from sqlalchemy.orm import Session
import models
from database import SessionLocal

def seed_db():
    db = SessionLocal()
    
    # Check if we already have games
    if db.query(models.Game).count() > 0:
        print("Database already seeded.")
        db.close()
        return

    print("Seeding database...")
    
    games = [
        models.Game(name="Math Whiz", category="Math", description="Test your basic arithmetic skills!"),
        models.Game(name="Science Explorer", category="Science", description="Discover cool facts about nature and space."),
        models.Game(name="History Buff", category="History", description="Travel back in time."),
        models.Game(name="Geography Master", category="Geography", description="Guess capitals and countries."),
        models.Game(name="Word Jumble", category="English", description="Unscramble the letters to find the word."),
        models.Game(name="Animal Silhouettes", category="Biology", description="Guess the animal from its shadow!"),
        models.Game(name="Space Voyage", category="Astronomy", description="Explore the solar system."),
        models.Game(name="Coding Basics", category="Computer Science", description="Learn logical thinking."),
        models.Game(name="Music Maestro", category="Arts", description="Identify instruments and notes."),
        models.Game(name="Language Learner", category="Languages", description="Basic words in different languages.")
    ]
    
    for g in games:
        db.add(g)
    db.commit()

    # Math Whiz
    game_math = db.query(models.Game).filter(models.Game.name == "Math Whiz").first()
    db.add_all([
        models.Question(game_id=game_math.id, question_text="What is 5 + 7?", correct_answer="12", fun_fact="12 is a dozen!"),
        models.Question(game_id=game_math.id, question_text="What is 10 x 3?", correct_answer="30", fun_fact="A month usually has 30 or 31 days.")
    ])

    # Animal Silhouettes (example of silhouette_svg usage)
    game_animal = db.query(models.Game).filter(models.Game.name == "Animal Silhouettes").first()
    db.add(
        models.Question(
            game_id=game_animal.id, 
            question_text="What animal is this?", 
            silhouette_svg="<svg width='100' height='100'><circle cx='50' cy='50' r='40' fill='black'/></svg>", # Fake SVG for demo
            correct_answer="Elephant", 
            fun_fact="Elephants are the largest existing land animals."
        )
    )

    db.commit()
    db.close()
    print("Seeding complete.")

if __name__ == "__main__":
    seed_db()
