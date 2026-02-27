\# TalentScout AI – Initial Technical Screening Assistant



TalentScout AI is a conversational AI-powered chatbot designed to conduct structured initial technical screening for candidates.



This project simulates a real-world AI-based screening workflow while maintaining clean architecture, strict validation, context control, and modular design.



---



\##  Objective



The purpose of this assistant is to:



\- Collect essential candidate details

\- Validate user inputs at every stage

\- Understand declared technical stack

\- Generate structured, role-aligned screening questions

\- Conduct a guided conversational assessment

\- Track progress through the assessment

\- Ensure secure and minimal data handling



This is designed as an \*\*initial screening tool\*\*, not a final evaluation system.



---



\##  Key Features



\- Conversational chatbot interface built with Streamlit

\- Unique Candidate ID verification

\- Field-level validation for:

&nbsp; - Full Name

&nbsp; - Email Address

&nbsp; - Phone Number

&nbsp; - Years of Experience

&nbsp; - Desired Position

&nbsp; - Current Location

&nbsp; - Tech Stack

\- Confirmation step before starting assessment

\- Editable specific fields (without restarting full process)

\- Structured 5-question assessment:

&nbsp; - 2 Technical Questions

&nbsp; - 1 Logical/Analytical Question (software-focused)

&nbsp; - 1 Role-Specific Question

&nbsp; - 1 Communication/Framing Question

\- Prompt-engineered question generation

\- Context-aware conversation flow

\- Fallback handling for invalid inputs

\- Exit command support

\- Progress tracking during assessment

\- Help \& Support section (Sidebar)

\- GDPR-friendly session-based data handling

\- Modular and scalable code architecture



---



\## Architecture Overview



The project follows separation of concerns for clarity and scalability:

talentscout-ai/

│

├── app.py # Streamlit UI layer

├── conversations.py # Conversation state machine

├── LLM\_Engine.py # LLM abstraction layer

├── prompts.py # Prompt engineering module

├── utils.py # Validation and helper functions





This modular approach makes the system easier to maintain and extend.



---



\## 🧩 Prompt Engineering Strategy



Prompts are carefully designed to:



\- Enforce structured output (exactly 5 questions)

\- Prevent generic or irrelevant responses

\- Restrict logical questions to software/data contexts

\- Avoid math puzzles and unrelated aptitude problems

\- Adjust difficulty based on candidate experience level

\- Ensure consistent numbered output for reliable parsing



---



\## 🔐 Data Privacy \& Handling



\- No persistent database storage implemented

\- All candidate data stored only in session memory

\- No logging of sensitive information

\- No exposure of API keys (handled via `.env`)

\- Minimal data retention principle followed



This ensures responsible handling of candidate information.



---



\## 🚀 Running the Application Locally



1\. Clone the repository

2\. Create a `.env` file and add:



&nbsp;  GROQ\_API\_KEY=your\_api\_key\_here



3\. Install dependencies:



&nbsp;  pip install -r requirements.txt



4\. Run the application:



&nbsp;  streamlit run app.py



---



\##  Demo



A short walkthrough video demonstrates:



\- Validation of inputs

\- Editable confirmation step

\- Structured question generation

\- Context handling

\- Progress tracking

\- Controlled session completion



---



\## Future Enhancements



Possible extensions include:



\- Persistent database integration

\- Sentiment analysis module

\- Admin dashboard for recruiters

\- Cloud deployment (AWS / GCP)

\- Rate limiting and monitoring



---



Built as part of an AI/ML technical assignment.

