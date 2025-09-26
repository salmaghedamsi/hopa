#!/usr/bin/env python3
"""
Script d'installation simplifié pour AgriTech Marketplace
"""

import os
import sys
from app import create_app, db
from app.models import User
import hashlib

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

def setup_database():
    """Initialise la base de données avec des données de test"""
    try:
        app = create_app()
        
        with app.app_context():
            print("🗃️  Création des tables...")
            db.create_all()
            
            print("👤 Création de l'utilisateur admin...")
            # Créer un utilisateur admin
            admin = User(
                username='admin',
                email='admin@agritech.tn',
                password_hash=hash_password('admin123'),
                user_type='expert'
            )
            db.session.add(admin)
            db.session.commit()
            
            print("✅ Installation terminée avec succès!")
            print("\n📋 Compte de test créé:")
            print("   Utilisateur: admin")
            print("   Mot de passe: admin123")
            print("\n🚀 Pour démarrer: python run.py")
            
    except Exception as e:
        print(f"❌ Erreur: {e}")
        import traceback
        traceback.print_exc()

if __name__ == '__main__':
    print("🌱 Installation d'AgriTech Marketplace...")
    setup_database()