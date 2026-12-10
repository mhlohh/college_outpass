College Outpass API

A backend API built with FastAPI to manage and automate student outpass requests, approvals, and tracking for college campuses.

Tech Stack

• Framework: FastAPI (Python)
• Package Manager: uv
• Containerization: Docker

Project Structure

Show Code
Download diagram SVG

Getting Started


Prerequisites

• uv (for local development)
• Docker (for containerized execution)

Local Setup (with uv)

1. Clone the repository:bash
git clone https://github.com/mhlohh/college_outpass.git
cd college_outpass
Use code with caution.
2. Install dependencies:bash
uv sync
Use code with caution.
3. Configure environment variables:
Create a .env file in the root directory and add your required configuration (e.g., database URL, secret keys).
4. Run the development server:bash
uv run uvicorn app.main:app --reload
Use code with caution.
The API will be available at http://localhost:8000 (interactive docs at http://localhost:8000/docs).

Running with Docker

1. Build the image:bash
docker build -t college-outpass .
Use code with caution.
2. Run the container:bash
docker run -d -p 8000:8000 --env-file .env --name outpass-api college-outpass
Use code with caution.

License

This project is open-source and available under the MIT License
