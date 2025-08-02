# Student Flat Finder AI API

A FastAPI backend to help students find the best rental flats from realestate.com.au, ranked for student-friendliness using GenAI.

## Features
- Input: university, budget, preferences
- Scrapes realestate.com.au for live listings
- Ranks by “student-friendliness” with AI
- Explains each recommendation
- Dockerized, cloud-ready

## Quickstart

```bash
git clone https://github.com/YOURUSERNAME/student-flat-finder.git
cd student-flat-finder
cp .env.example .env
# Add your OpenAI key
docker build -t student-flat-finder .
docker run -p 8000:8000 --env-file .env student-flat-finder
# Try http://localhost:8000/docs
```
