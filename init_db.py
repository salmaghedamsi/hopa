from app import create_app, db
from app.models import User
from app.utils.helpers import hash_password

app = create_app()

def init_database():
    with app.app_context():
        # Créer les tables
        db.create_all()
        
        # Vérifier si des utilisateurs existent déjà
        if not User.query.first():
            # Créer des utilisateurs de test
            users = [
                User(
                    username='farmer1',
                    email='farmer@agritech.tn',
                    password_hash=hash_password('farmer123'),
                    user_type='farmer',
                    region='Sfax'
                ),
                User(
                    username='buyer1', 
                    email='buyer@agritech.tn',
                    password_hash=hash_password('buyer123'),
                    user_type='buyer',
                    region='Tunis'
                ),
                User(
                    username='investor1',
                    email='investor@agritech.tn',
                    password_hash=hash_password('investor123'),
                    user_type='investor',
                    region='Sousse'
                )
            ]
            
            for user in users:
                db.session.add(user)
            
            db.session.commit()
            
            print("✅ Base de données initialisée avec succès!")
            print("\n👥 Comptes de test créés:")
            print("   Agriculteur: farmer1 / farmer123")
            print("   Acheteur: buyer1 / buyer123")
            print("   Investisseur: investor1 / investor123")
            print("\n🚀 Lancez l'application avec: python run.py")
        else:
            print("✅ Base de données déjà initialisée")

if __name__ == '__main__':
    init_database()