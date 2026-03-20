# Requirements Verification Questions

Please answer the following questions to help clarify the requirements for the Table Order service.
Each question has multiple choice options. Fill in your choice after the [Answer]: tag.
If none of the options match, choose "Other" and describe your preference.

---

## Question 1
What backend framework and language should be used for the server system?

A) Node.js with Express
B) Node.js with NestJS
C) Python with FastAPI
D) Java with Spring Boot
E) Other (please describe after [Answer]: tag below)

[Answer]: C

## Question 2
What database should be used for data storage?

A) PostgreSQL
B) MySQL
C) MongoDB
D) SQLite (development only, with migration path)
E) Other (please describe after [Answer]: tag below)

[Answer]: D

## Question 3
What frontend framework should be used for the customer and admin interfaces?

A) React (with Vite)
B) Next.js
C) Vue.js (with Vite)
D) Vanilla HTML/CSS/JavaScript
E) Other (please describe after [Answer]: tag below)

[Answer]: A

## Question 4
Should the customer UI and admin UI be separate applications or a single application with routing?

A) Single application with route-based separation (e.g., /customer, /admin)
B) Two completely separate frontend applications
C) Single application with role-based rendering
D) Other (please describe after [Answer]: tag below)

[Answer]: A

## Question 5
What is the expected scale for the MVP? (concurrent tables per store)

A) Small scale (1-20 tables per store)
B) Medium scale (20-50 tables per store)
C) Large scale (50-100+ tables per store)
D) Other (please describe after [Answer]: tag below)

[Answer]: D, MVP라 1~10 개면 될거 같아

## Question 6
How should menu images be handled?

A) External URL references only (images hosted elsewhere)
B) File upload to local server storage
C) File upload to cloud storage (e.g., AWS S3)
D) Other (please describe after [Answer]: tag below)

[Answer]: A

## Question 7
Is multi-store support needed in the MVP? (single server managing multiple stores)

A) Yes - one server instance serves multiple stores
B) No - one server instance per store
C) Other (please describe after [Answer]: tag below)

[Answer]: A

## Question 8
What styling approach should be used for the frontend?

A) Tailwind CSS
B) CSS Modules / plain CSS
C) Styled Components / Emotion (CSS-in-JS)
D) UI component library (e.g., MUI, Ant Design, shadcn/ui)
E) Other (please describe after [Answer]: tag below)
 
[Answer]: A

## Question 9
How should the application be deployed for the MVP?

A) Single server deployment (backend serves frontend static files)
B) Separate frontend (static hosting) and backend deployments
C) Docker containerized deployment
D) Cloud platform (AWS, GCP, etc.) with managed services
E) Other (please describe after [Answer]: tag below)

[Answer]: E local에 구성할 예정

## Question 10
What level of test coverage is expected for the MVP?

A) Minimal - basic unit tests for critical business logic only
B) Standard - unit tests + API integration tests
C) Comprehensive - unit tests + integration tests + E2E tests
D) Other (please describe after [Answer]: tag below)

[Answer]: A

## Question 11: Security Extensions
Should security extension rules be enforced for this project?

A) Yes - enforce all SECURITY rules as blocking constraints (recommended for production-grade applications)
B) No - skip all SECURITY rules (suitable for PoCs, prototypes, and experimental projects)
C) Other (please describe after [Answer]: tag below)

[Answer]: B
