from app import create_app

app = create_app()

# Test si les templates existent
with app.app_context():
    try:
        templates = [
            'index.html',
            'market_insights.html', 
            'products.html',
            'login.html',
            'register.html'
        ]
        
        for template in templates:
            try:
                app.jinja_env.get_template(template)
                print(f"✅ {template} - OK")
            except:
                print(f"❌ {template} - MANQUANT")
                
    except Exception as e:
        print(f"Erreur: {e}")