LawVriksh Blog API
A FastAPI-based blog backend with authentication, posts, comments, and likes.
Supports JWT-based authentication and environment-based configuration.

📦 Features
User Auth: Register, login, and get current user

Posts: Create, read, update, delete posts

Likes: Like posts (one like per user per post)

Comments: Add comments to posts

Environment Variables: Secrets stored in .env (not committed to Git)

SQLite / PostgreSQL Support

⚙️ Installation
bash
Copy code
# Clone repo
git clone https://github.com/your-username/backend-intern-crud.git
cd backend-intern-crud

# Create virtual environment
python -m venv .venv
source .venv/bin/activate  # Linux/Mac
.venv\Scripts\activate     # Windows

# Install dependencies
pip install -r requirements.txt
🔑 Environment Variables
Create a .env file in the root folder:

env
Copy code
DATABASE_URL=sqlite:///./blog.db
JWT_SECRET=your_random_secret_key
JWT_ALGORITHM=HS256
JWT_EXPIRATION_MINUTES=60
APP_ENV=development
DEMO_USERNAME=demo_user
DEMO_PASSWORD=demo123
CORS_ALLOW_ORIGINS=*
⚠️ Never commit .env to GitHub.
Keep secrets safe in deployment environments.

🚀 Running the Server
If your main.py is inside src folder:

bash
Copy code
uvicorn src.main:app --reload
Visit API docs: http://127.0.0.1:8000/docs

🧪 Running Tests
A built-in Python test script (test_api.py) will check:

User registration

Login & JWT token retrieval

Post creation, listing, updating

Like & comment functionality

Current user info

bash
Copy code
python test_api.py
If all goes well:

css
Copy code
🎉 All tests passed successfully!
📂 Project Structure
bash
Copy code
backend-intern-crud/
│── src/
│   ├── main.py          # FastAPI app entrypoint
│   ├── database.py      # Database connection
│   ├── models.py        # SQLAlchemy models
│   ├── schemas.py       # Pydantic schemas
│   ├── auth.py          # Authentication routes
│   ├── posts.py         # Post routes
│   ├── comments.py      # Comment routes
│   ├── likes.py         # Like routes
│── test_api.py          # Automated API tests
│── requirements.txt
│── .env                 # Environment variables (ignored by Git)
│── README.md



AUTHOR: KAMAL REDDY G