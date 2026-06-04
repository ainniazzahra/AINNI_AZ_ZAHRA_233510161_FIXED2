from app import create_app

app = create_app()

# Vercel needs the app object named 'app' at module level
if __name__ == '__main__':
    app.run()
