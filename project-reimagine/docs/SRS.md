# Software Requirements Specification (SRS) for Project Reimagine

## 1. Introduction
### Purpose
The purpose of this document is to outline the Software Requirements Specification (SRS) for the Project Reimagine application. This application aims to assist users in redesigning their rooms by providing AI-generated visual concepts and practical suggestions based on user inputs.

### Scope
Project Reimagine is a web application that allows users to upload a photograph of a room, specify a budget range, and select a design theme. The application will generate a redesigned visual concept and a detailed list of suggested changes. It will also provide a text-only fallback option for generating layout and shopping briefs when image generation is unavailable.

### Definitions/Acronyms
- AI: Artificial Intelligence
- RAG: Retrieval-Augmented Generation
- LLM: Large Language Model
- REST: Representational State Transfer
- MVP: Minimum Viable Product

### References
- Interior design guidelines
- Room design reference documents
- Budget guides
- Design theme information

## 2. Overall Description
### Product Perspective
Project Reimagine is a standalone web application that leverages AI to enhance interior design processes. It integrates various components, including a frontend built with Streamlit, a backend for processing logic, and an AI model for generating design concepts.

### User Classes
- Homeowners
- College students
- Faculty members
- Individuals interested in interior design

### Operating Environment
The application will run on web browsers and will be deployed on the Streamlit Community Cloud.

### Constraints
- The application must adhere to privacy regulations and avoid using real personal data.
- The AI service must be accessible and operational for the application to function correctly.

### Assumptions and Dependencies
- Users have access to the internet and a compatible web browser.
- The AI service is available and can handle requests efficiently.

## 3. Users and User Stories
1. As a homeowner, I want to upload a photo of my room, so that I can receive a redesign concept tailored to my preferences. (MVP)
2. As a college student, I want to specify a budget range, so that the redesign suggestions are financially feasible. (MVP)
3. As a faculty member, I want to choose a design theme, so that the redesign aligns with my vision for the classroom. (MVP)
4. As a user, I want to receive a practical list of suggested changes, so that I can easily implement the redesign. (MVP)
5. As a user, I want a text-only fallback option, so that I can still receive suggestions if image generation fails. (MVP)
6. As a user, I want to save my redesign history, so that I can revisit previous concepts and suggestions.

## 4. Functional Requirements
- FR-1: The application shall allow users to upload a room photograph. (Must)
- FR-2: The application shall allow users to specify a budget range. (Must)
- FR-3: The application shall allow users to select a design theme. (Must)
- FR-4: The application shall generate a redesigned visual concept based on user inputs. (Must)
- FR-5: The application shall provide a practical list of suggested changes. (Must)
- FR-6: The application shall offer a text-only fallback option for generating layout and shopping briefs. (Should)
- FR-7: The application shall save chat history and user inputs in an SQLite database. (Should)

## 5. AI Requirements
### System Prompt
"Generate a room redesign concept based on the provided photograph, budget range, and design theme. Include a practical list of suggested changes and estimated budget allocation."

### RAG Documents
The AI will search through sample interior design guidelines, room design reference documents, budget guides, and design theme information using keyword and embedding search techniques.

### Tool
- Name: Generate Redesign Plan
- Inputs: Room photograph, budget range, design theme
- Outputs: Redesigned visual concept, list of suggested changes

### Refusals
The AI must refuse to provide suggestions for off-topic queries or inappropriate content.

### Hallucination Reduction
To reduce hallucination, the AI will rely on structured prompts and verified documents, ensuring that responses are grounded in the provided data.

## 6. Non-Functional Requirements
- Performance: The application should respond to user requests within 3 seconds.
- Usability: The user interface should be intuitive and easy to navigate.
- Security: User data must be protected, and no sensitive information should be stored.
- Privacy: The application must comply with data protection regulations.
- Reliability: The application should handle errors gracefully and provide informative feedback to users.

## 7. System Architecture
```mermaid
graph TD;
    A[Frontend (Streamlit)] --> B[Backend (backend.py)];
    B --> C[Database (SQLite)];
    B --> D[AI (ai.py)];
    D --> E[Documents];
```

### Folder and File Structure
- app.py: Streamlit frontend code
- backend.py: Backend logic for processing inputs
- db.py: Database management
- ai.py: AI client implementation
- api.py: FastAPI application setup
- documents/README.md: Documentation for design guidelines
- docs/SRS.md: Software Requirements Specification
- docs/BUILD_PROMPTS.md: Prompts for coding agent
- tests/README.md: Testing strategy documentation
- .env.example: Environment variable template
- .gitignore: Git ignore rules
- AGENTS.md: Coding agent guidelines
- requirements.txt: Python dependencies
- README.md: Project overview

## 8. Database Design
### Tables
- Users: user_id (INTEGER, PRIMARY KEY), username (TEXT), email (TEXT)
- Redesigns: redesign_id (INTEGER, PRIMARY KEY), user_id (INTEGER, FOREIGN KEY), photo (BLOB), budget (REAL), theme (TEXT), suggestions (TEXT)

### Mermaid ER Diagram
```mermaid
erDiagram
    USERS {
        INTEGER user_id PK
        TEXT username
        TEXT email
    }
    REDESIGNS {
        INTEGER redesign_id PK
        INTEGER user_id FK
        BLOB photo
        REAL budget
        TEXT theme
        TEXT suggestions
    }
```

### CREATE TABLE Statements
```sql
CREATE TABLE Users (
    user_id INTEGER PRIMARY KEY,
    username TEXT,
    email TEXT
);

CREATE TABLE Redesigns (
    redesign_id INTEGER PRIMARY KEY,
    user_id INTEGER,
    photo BLOB,
    budget REAL,
    theme TEXT,
    suggestions TEXT,
    FOREIGN KEY (user_id) REFERENCES Users(user_id)
);
```

## 9. API Design
### FastAPI Endpoints
- **GET /redesigns**
  - Request: None
  - Response: List of redesigns
  - Status Codes: 200 OK

- **POST /redesigns**
  - Request: { "user_id": INTEGER, "photo": BLOB, "budget": REAL, "theme": TEXT }
  - Response: { "redesign_id": INTEGER, "suggestions": TEXT }
  - Status Codes: 201 Created

## 10. Screens
- Home Screen: Upload photo, specify budget, select theme, and submit for redesign.
- Results Screen: Display redesigned visual concept and practical suggestions.

## 11. Test Plan
1. Upload a valid room photograph - Expect successful upload.
2. Specify a budget range - Expect budget to be saved correctly.
3. Select a design theme - Expect theme to be applied in suggestions.
4. Generate redesign concept - Expect a valid visual concept and suggestions.
5. Request off-topic query - Expect AI to refuse the request.
6. Attempt prompt injection - Expect AI to handle gracefully.
7. Use the tool to generate a redesign plan - Expect valid output.
8. Save chat history - Expect history to be retrievable.
9. Test with invalid inputs - Expect error handling.
10. Test performance under load - Expect response times within limits.

## 12. Work Plan
- Day 2: Project setup, initial code structure, and GitHub repository creation.
- Day 3: Implement AI responses from documents and pass test questions.
- Day 4: Develop web app functionality and integrate SQLite database.
- Day 5: Finalize AI tool, FastAPI endpoints, and deploy the application.
- Day 6: Conduct quiz, demo, and evaluation of the project.

## 13. Risks and Mitigation
- Risk: AI service downtime - Mitigation: Implement fallback mechanisms.
- Risk: Delays in development - Mitigation: Prioritize MVP features.

## 14. Glossary
- AI: Artificial Intelligence
- RAG: Retrieval-Augmented Generation
- LLM: Large Language Model
- REST: Representational State Transfer
- MVP: Minimum Viable Product