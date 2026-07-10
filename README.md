# AI-First CRM | HCP Interaction Module

An AI-powered Customer Relationship Management (CRM) system for Healthcare Professionals (HCPs). The application allows medical representatives to log interactions in natural language while leveraging LangGraph and Groq LLM to automatically extract structured information, manage interaction history, generate summaries, recommend products, suggest follow-up actions, and validate interaction details.

## Features

- Log HCP interactions using natural language
- Automatically extract structured interaction details
- Search previous interactions
- Edit interaction details
- Delete interactions
- Generate AI-powered interaction summaries
- Recommend suitable products
- Suggest intelligent follow-up actions
- Validate interaction completeness
- Store interaction history in MySQL

## Tech Stack

### Frontend

- React.js
- Material UI
- Axios

### Backend

- FastAPI
- LangGraph
- Groq LLM
- SQLAlchemy

### Database

- MySQL

### Development Tools

- Python
- Node.js
- VS Code
- Git
- GitHub

## System Architecture

                User
                  │
                  ▼
          React Frontend
                  │
                  ▼
          FastAPI Backend
                  │
                  ▼
          LangGraph Router
          ┌───────┴────────┐
          ▼                ▼
      Groq LLM         MySQL Database
          │                │
          └───────┬────────┘
                  ▼
           Structured Response
                  │
                  ▼
            React Frontend


## Project Structure


AI-HCP-CRM
│
├── backend
│   ├── app
│   │   ├── api
│   │   ├── core
│   │   ├── database
│   │   ├── graph
│   │   ├── models
│   │   ├── schemas
│   │   └── tools
│   ├── .env
│   ├── main.py
│   └── requirements.txt
│
├── frontend
│   ├── src
│   │   ├── components
│   │   ├── pages
│   │   ├── api
│   │   ├── services
│   │   └── styles
│   ├── package.json
│   └── vite.config.js
│
└── README.md

## Installation

### Clone the repository

git clone https://github.com/YOUR_USERNAME/AI-HCP-CRM.git

cd AI-HCP-CRM

### Backend Setup

Navigate to the backend folder:

```bash
cd backend
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it:

Windows

```bash
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the FastAPI server:

```bash
uvicorn main:app --reload
```

The backend will run on:

```text
http://127.0.0.1:8000
```

### Frontend Setup

Open a new terminal.

Navigate to the frontend folder:

```bash
cd frontend
```

Install dependencies:

```bash
npm install
```

Run the development server:

```bash
npm run dev
```

Frontend URL:

```text
http://localhost:5173
```
## Environment Variables

Create a `.env` file inside the backend folder.

Example:

```env
DATABASE_URL=mysql+pymysql://username:password@localhost:3306/ai_hcp_crm

GROQ_API_KEY=your_groq_api_key
```

## API Endpoints

| Method | Endpoint | Description |
|---------|----------|-------------|
| POST | `/interaction/log` | Log interaction using natural language |
| GET | `/search/{hcp_name}` | Search interactions by HCP |
| GET | `/health` | Check API health |
| GET | `/` | Root endpoint |

## Application Workflow

1. User enters an interaction in natural language.
2. The React frontend sends the request to the FastAPI backend.
3. LangGraph routes the request to the appropriate tool.
4. Groq LLM extracts structured information or generates a response.
5. Interaction data is stored or retrieved from MySQL.
6. The backend sends the response back to the frontend.
7. The Interaction Details panel updates automatically.

## Screenshots

### Home Page

![Home Page](screenshots/home-page.png)


### Log Interaction

![Log Interaction](screenshots/interaction-logged.png)


### Search Interaction

![Search](screenshots/search.png)


### Interaction Summary

![Summary](screenshots/summary.png)


### Product Recommendation

![Product](screenshots/product-recommendation.png)


### Swagger API

![Swagger](screenshots/swagger-api.png)

## Future Improvements

- User authentication and authorization
- Dashboard with analytics and reports
- Voice-based interaction logging
- Email reminders for follow-up actions
- Export interactions to PDF or Excel
- Advanced filtering and pagination

## Author

Nida Korabu

- GitHub: https://github.com/YOUR_USERNAME
- LinkedIn: https://www.linkedin.com/in/YOUR_LINKEDIN/