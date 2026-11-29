# StudyVault

### Your documents. Organized. Secure. Accessible.

StudyVault is a full-stack document management platform that helps users upload, organize, search, and manage PDF documents in one place.

<p align="center">
  <a href="https://studyvault-frontend-kohl.vercel.app"><strong>Live Application</strong></a> ·
  <a href="https://github.com/BHANUCHARAN888/StudyVault"><strong>GitHub Repository</strong></a>
</p>

---

## 📸 Screenshots

### Desktop View

<p align="center">
  <img src="docs/images/Login_page.png" width="32%" alt="StudyVault Login" />
  <img src="docs/images/MyDOC_Page.png" width="32%" alt="StudyVault Documents" />
  <img src="docs/images/MySUB_Page.png" width="32%" alt="StudyVault Subjects" />
</p>

### Mobile View

<p align="center">
  <img src="docs/images/MyDOC_mobile.jpeg" width="30%" alt="StudyVault Documents Mobile" />
  <img src="docs/images/MySUB_mobile.jpeg" width="30%" alt="StudyVault Subjects Mobile" />
  <img src="docs/images/Sidebar_mobile.jpeg" width="30%" alt="StudyVault Mobile Sidebar" />
</p>
---

## Features

| Feature | Description |
|---|---|
| Authentication | Registration, login, JWT authentication |
| Email Verification | Verify accounts and resend verification links |
| Password Recovery | Forgot password and secure reset workflow |
| PDF Management | Upload, open, rename, and delete documents |
| Subject Organization | Create and manage document subjects |
| Search & Filtering | Search, filter, sort, and paginate documents |
| Private Storage | Store PDF files in private cloud storage |
| Responsive UI | Access the application across desktop and mobile |

---

## Technology Stack

| Layer | Technologies |
|---|---|
| Frontend | React 19, Vite, JavaScript |
| Backend | Python, FastAPI |
| Database | PostgreSQL |
| ORM | SQLAlchemy 2 |
| Migrations | Alembic |
| Validation | Pydantic |
| Authentication | JWT, Argon2 |
| File Storage | Backblaze B2 |
| Email Service | Google Apps Script |
| Testing | Pytest |
| Frontend Hosting | Vercel |
| Backend Hosting | Render |
| Database Hosting | Neon |

---

## Architecture

```mermaid
flowchart TD
    A[User] --> B[React Frontend]
    B --> C[FastAPI Backend]
    C --> D[(PostgreSQL)]
    C --> E[Private Backblaze B2 Storage]
    C --> F[Email Relay]
```

**Application flow**

- **React:** Provides the user interface.
- **FastAPI:** Handles API requests, authentication, and application logic.
- **PostgreSQL:** Stores user accounts, subjects, and document metadata.
- **Backblaze B2:** Stores PDF files privately.
- **Email Relay:** Handles verification and password recovery emails.

---

## Security

- Argon2 password hashing.
- JWT-based authentication.
- User-specific document ownership validation.
- PDF file signature and size validation.
- Private cloud object storage.
- Token-based email verification and password recovery.
- Environment variables for sensitive configuration.

---

## Run Locally

### Prerequisites

- Python 3.10+
- Node.js and npm
- PostgreSQL
- Git

### 1. Clone the repository

```bash
git clone https://github.com/BHANUCHARAN888/StudyVault.git
cd StudyVault
```

### 2. Backend setup

Create a virtual environment:

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file in the project root and configure the required database, authentication, email, and storage environment variables.

Run database migrations:

```bash
python -m alembic upgrade head
```

Start the backend:

```bash
uvicorn app.main:app --reload
```

Backend: `http://127.0.0.1:8000`

API documentation: `http://127.0.0.1:8000/docs`

### 3. Frontend setup

Open another terminal:

```bash
cd frontend
npm install
```

Create `frontend/.env`:

```env
VITE_API_BASE_URL=http://127.0.0.1:8000
```

Start the frontend:

```bash
npm run dev
```

Frontend: `http://localhost:5173`

---

## Environment Configuration

Configure the required environment variables for your deployment:

| Variable | Purpose |
|---|---|
| `DATABASE_URL` | PostgreSQL connection |
| `JWT_SECRET_KEY` | JWT signing secret |
| `FRONTEND_URL` | Frontend application URL |
| `EMAIL_RELAY_URL` | Email relay endpoint |
| `EMAIL_RELAY_SECRET` | Email relay authentication |
| `B2_KEY_ID` | Backblaze B2 key ID |
| `B2_APPLICATION_KEY` | Backblaze B2 application key |
| `B2_BUCKET_NAME` | Storage bucket name |
| `B2_ENDPOINT_URL` | Backblaze B2 endpoint |
| `B2_REGION` | Storage region |

Never commit `.env` files or sensitive credentials to GitHub.

---

## Testing

Backend tests are implemented using Pytest.

Run the test suite:

```bash
pytest
```

**Latest verified result: 28 tests passed.**

---

## Deployment

| Service | Platform |
|---|---|
| Frontend | Vercel |
| Backend API | Render |
| PostgreSQL Database | Neon |
| PDF Storage | Backblaze B2 |
| Email Relay | Google Apps Script |

---

## Future Improvements

- AI-powered document summarization.
- Semantic document search.
- Retrieval-Augmented Generation (RAG).
- Chat with uploaded documents.

---

## Project Status

**StudyVault V1 — Released**

Built as a full-stack project focused on backend engineering, authentication, database design, API development, and cloud deployment.

---

## Author

**Bhanu Charan Kalla**

B.Tech — Data Science

[GitHub Profile](https://github.com/BHANUCHARAN888)

---

If you find StudyVault useful or interesting, consider giving the repository a ⭐.

**Built with purpose. Engineered with care.**