from app import create_app

app = create_app()

if __name__ == '__main__':
    print("=" * 60)
    print("🚀 AgriTech Marketplace - Starting Application")
    print("=" * 60)
    print("🌐 Server: http://localhost:5000")
    print("⚡ Debug Mode: ON")
    print("🛑 Stop: Ctrl+C")
    print("=" * 60)
    
    app.run(debug=True, host='0.0.0.0', port=5000)