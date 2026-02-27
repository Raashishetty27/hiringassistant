# conversation.py

from prompts import generate_questions_prompt
from LLM_Engine import query_llm
from utils import (
    parse_questions,
    validate_name,
    validate_email,
    validate_phone,
    validate_experience,
    validate_text_field,
    validate_tech_stack,
    validate_candidate_id
)

def format_summary(data):
    return f"""
Please review your details:

- Candidate ID: {data.get('candidate_id')}
- Full Name: {data.get('name')}
- Email Address: {data.get('email')}
- Phone Number: {data.get('phone')}
- Years of Experience: {data.get('experience')}
- Desired Position: {data.get('position')}
- Current Location: {data.get('location')}
- Tech Stack: {data.get('tech_stack')}

Type **confirm** to proceed  
Type **edit** to modify a specific field
"""

def handle_stage(state, user_input):

    if state["stage"] == "completed":
        return "This assessment has already concluded."

    # ================= CANDIDATE ID =================
    if state["stage"] == "candidate_id":

        if not validate_candidate_id(user_input):
            return "Invalid Candidate ID. Enter alphanumeric ID (5–20 characters)."

        state["data"]["candidate_id"] = user_input
        state["stage"] = "name"
        return "Candidate ID verified. What is your Full Name?"

    # ================= NAME =================
    elif state["stage"] == "name":

        if not validate_name(user_input):
            return "Invalid name. Use alphabets only."

        state["data"]["name"] = user_input
        state["stage"] = "email"
        return "Please provide your Email Address."

    # ================= EMAIL =================
    elif state["stage"] == "email":

        if not validate_email(user_input):
            return "Invalid email format."

        state["data"]["email"] = user_input
        state["stage"] = "phone"
        return "Enter your phone number including country code if applicable (digits only)."

    # ================= PHONE =================
    elif state["stage"] == "phone":

        if not validate_phone(user_input):
            return "Invalid phone number. Enter 10–15 digits only."

        state["data"]["phone"] = user_input
        state["stage"] = "experience"
        return "How many Years of Experience do you have?"

    # ================= EXPERIENCE =================
    elif state["stage"] == "experience":

        if not validate_experience(user_input):
            return "Enter a valid number."

        state["data"]["experience"] = int(user_input)
        state["stage"] = "position"
        return "What Desired Position are you applying for?"

    # ================= POSITION =================
    elif state["stage"] == "position":

        if not validate_text_field(user_input):
            return "Invalid role title."

        state["data"]["position"] = user_input
        state["stage"] = "location"
        return "Please share your Current Location."

    # ================= LOCATION =================
    elif state["stage"] == "location":

        if not validate_text_field(user_input):
            return "Invalid location."

        state["data"]["location"] = user_input
        state["stage"] = "techstack"
        return "Please declare your complete Tech Stack."

    # ================= TECH STACK =================
    elif state["stage"] == "techstack":

        if not validate_tech_stack(user_input):
            return "Tech stack seems incomplete."

        state["data"]["tech_stack"] = user_input
        state["stage"] = "confirm"
        return format_summary(state["data"])

    # ================= CONFIRMATION =================
    elif state["stage"] == "confirm":

        if user_input.lower() == "edit":
            state["stage"] = "edit_field"
            return "Which field would you like to edit? (name / email / phone / experience / position / location / techstack)"

        if user_input.lower() != "confirm":
            return "Please type 'confirm' to proceed or 'edit' to modify details."

        # Generate Questions
        prompt = generate_questions_prompt(
            state["data"]["tech_stack"],
            state["data"]["experience"],
            state["data"]["position"]
        )

        raw = query_llm(prompt)

        if not raw:
            return "Error generating questions. Please try again."

        questions = parse_questions(raw)

        if len(questions) < 5:
            return "Unable to generate structured questions. Please refine tech stack."

        state["questions"] = questions
        state["current_q"] = 0
        state["stage"] = "interview"

        return f"Details confirmed. Let us begin.\n\n{questions[0]}"

    # ================= SELECT FIELD TO EDIT =================
    elif state["stage"] == "edit_field":

        editable_fields = ["name", "email", "phone", "experience", "position", "location", "techstack"]

        if user_input.lower() not in editable_fields:
            return "Invalid field. Choose from: name, email, phone, experience, position, location, techstack."

        state["stage"] = f"edit_{user_input.lower()}"
        return f"Please enter new value for {user_input.lower()}."

    # ================= HANDLE EDIT INPUT =================
    elif state["stage"].startswith("edit_"):

        field = state["stage"].replace("edit_", "")

        # Validate based on field
        if field == "name" and not validate_name(user_input):
            return "Invalid name format."

        if field == "email" and not validate_email(user_input):
            return "Invalid email format."

        if field == "phone" and not validate_phone(user_input):
            return "Invalid phone number."

        if field == "experience" and not validate_experience(user_input):
            return "Invalid experience number."

        if field in ["position", "location"] and not validate_text_field(user_input):
            return "Invalid input."

        if field == "techstack" and not validate_tech_stack(user_input):
            return "Invalid tech stack."

        # Save updated value
        if field == "experience":
            state["data"][field] = int(user_input)
        else:
            state["data"][field] = user_input

        state["stage"] = "confirm"
        return format_summary(state["data"])

    # ================= INTERVIEW =================
    elif state["stage"] == "interview":

        state["current_q"] += 1

        if state["current_q"] < len(state["questions"]):
            return state["questions"][state["current_q"]]
        else:
            state["stage"] = "completed"
            return """
Assessment Completed.

Thank you for your time.

Your responses have been securely recorded.
Our hiring team will contact you regarding next steps.
"""