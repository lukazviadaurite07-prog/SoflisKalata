from ext import app
from routes import *  # ← MOVE HERE

if __name__ == "__main__":
    app.run(port=5001, debug=False)