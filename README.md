🎯 What is CrimeGraphRAG?

CrimeGraphRAG is an AI-powered crime investigation system that helps analyze criminal networks and relationships by combining:

🧠 Large Language Models (LLMs) for natural language understanding

🕸️ Neo4j Knowledge Graphs for storing complex crime relationships

🔗 Graph RAG architecture for accurate and explainable AI responses

Traditional AI systems may hallucinate when answering questions about specialized databases. CrimeGraphRAG avoids this by generating database queries that retrieve real data from the knowledge graph, ensuring reliable results.

✨ Key Features
💬 Conversational AI Assistant

Natural language crime investigation queries

Multi-turn conversations with context memory

Follow-up questions without repeating context

Example queries:

Which criminal organizations operate in Chicago?
Show me all members of West Side Crew
What crimes have they committed?
Which gang members own weapons?
Show everyone connected to Marcus Rivera within 2 degrees
📊 Knowledge Graph Schema
Entity Types

Person

Crime

Location

Organization

Evidence

Weapon

Vehicle

Investigator

ModusOperandi

🚀 Installation
Prerequisites

Make sure you have:

Python 3.8+

Neo4j Desktop or Neo4j Community Edition

Git (optional)

Step 1: Clone the Repository
git clone https://github.com/ManishKondoju/CrimeInvestigationGraph.git
cd CrimeInvestigationGraph
Step 2: Install Dependencies

Create a virtual environment (recommended):

python -m venv venv

Activate environment

Mac / Linux:

source venv/bin/activate

Windows:

venv\Scripts\activate

Install required packages:

pip install -r requirements.txt
Step 3: Setup Neo4j

Download Neo4j Desktop

https://neo4j.com/download/

Steps:

Create a new project

Create a database

Set a password

Start the database

Typical connection:

bolt://localhost:7687
Step 4: Configure Environment Variables

Create a .env file in the project root.

NEO4J_URI=bolt://localhost:7687
NEO4J_USER=neo4j
NEO4J_PASSWORD=your_password
OPENAI_API_KEY=your_openrouter_api_key

To generate an OpenRouter API key:

Go to https://openrouter.ai

Create an account

Generate an API key

Add it to .env

Step 5: Load Data into Neo4j

Run the data loading script.

python load_data.py

This will populate the database with:

Crime records

Suspects

Organizations

Evidence

Locations

Vehicles

Weapons

🎮 Usage

Start the application.

streamlit run app.py

Open the browser:

http://localhost:8501
Application Sections
Dashboard

Displays:

Crime statistics

Crime hotspots

Crime distribution

Activity insights

AI Assistant

Ask investigation questions in natural language.

Example:

Which gangs operate in Chicago?
Tell me about West Side Crew
What crimes have they committed?
Which members own weapons?
Network Visualization

Explore connections between:

suspects

crimes

organizations

locations

evidence

Interactive graph features:

zoom

drag nodes

explore relationships


