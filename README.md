# PassFlow API 🔐

PassFlow is a lightweight REST API designed to generate secure random passwords based on user-defined preferences.

This is my third backend engineering project, built as part of my journey towards becoming a Backend, DevOps, and Cloud Engineer.

The goal is to strengthen my understanding of Python, REST APIs, secure random generation, input validation, and basic security principles.

## 📌 Project Status

🚧 Currently in development.

## 🛠️ Technologies

- Python — Backend programming language
- FastAPI — REST API development
- Uvicorn — Application server
- Secrets — Cryptographically secure random generation
- String — Character set management
- Swagger UI — Interactive API documentation
- Git — Version control
- GitHub — Source code management
- GitHub Codespaces — Cloud development environment

## ✨ Planned Features

- Random password generation
- Customizable password length
- Uppercase and lowercase letters
- Optional numbers
- Optional special characters
- Input validation
- Error handling
- Interactive API documentation
- Application health checks

## 🔗 API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | / | Welcome message |
| GET | /generate | Generate a password |
| GET | /health | Check application health |

## 📖 Example API Request

`GET /generate?length=16&numbers=true&symbols=true`

Example response:

```json
{
    "password": "K7#mP2@xL9!qR4&w",
    "length": 16,
    "numbers": true,
    "symbols": true
}
```

The password above is illustrative. Actual passwords will be randomly generated.

## 🧠 The Process

I started this project to build upon the knowledge gained from TaskFlow API and CalcFlow API.

PassFlow introduces secure random generation and basic security concepts while allowing me to continue practising Python functions, query parameters, conditional statements, and REST API development.

## ⚙️ How I'm Building It

- [ ] Create GitHub repository.
- [ ] Set up GitHub Codespaces.
- [ ] Create a virtual environment.
- [ ] Install dependencies.
- [ ] Configure FastAPI.
- [ ] Implement welcome endpoint.
- [ ] Implement password generation.
- [ ] Add password customization.
- [ ] Implement input validation.
- [ ] Implement error handling.
- [ ] Add health check endpoint.
- [ ] Test API endpoints.
- [ ] Complete documentation.

## 📚 What I'm Learning

- Python strings
- Python standard library
- Secure random generation
- Boolean query parameters
- Conditional statements
- Python loops
- Input validation
- Security fundamentals
- REST API development
- API testing
- Git and GitHub workflows

## 🔮 Future Improvements

- Password strength evaluation
- Passphrase generation
- Automated testing
- Docker containerization
- CI/CD automation
- Cloud deployment
- Frontend interface

## 🔒 Security

PassFlow is an educational project designed to use Python's secrets module for password generation.

Generated passwords will not intentionally be stored in a database or logged. This project is not intended to replace an established password manager.

## 🚀 How to Run the Project

Planned setup instructions:

### 1. Clone the repository

### 2. Navigate into the project directory

### 3. Create a virtual environment

### 4. Activate the virtual environment

### 5. Install dependencies

### 6. Start the application

### 7. Access the application

- API: http://localhost:8000
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

For GitHub Codespaces, use the forwarded port 8000 URL.

## 🎥 Live Demo

A demonstration will be added after the first working release.

## 👨‍💻 Author

Developed by [Emmanuel](https://github.com/emmanuelojays).

*Learning by building, growing through challenges, and improving one commit at a time.*
