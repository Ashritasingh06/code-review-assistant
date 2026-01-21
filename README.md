🧠 Code Review Assistant using Python & Streamlit
📌 Objective
To build an interactive web-based application that analyzes Python code quality and provides feedback such as linting issues, code complexity, and improvement suggestions using static code analysis tools.

📂 Project Overview
This project allows users to paste Python code into a Streamlit web app and receive automated feedback. It is useful for beginners and developers who want quick insights into code quality and best practices.

🧰 Tools & Technologies
Python
Streamlit
Pylint
VS Code
Git & GitHub

⚙️ Features
Paste Python code directly into the web app
Analyze code quality using pylint
Display warnings, errors, and suggestions
Simple and user-friendly UI using Streamlit

🧪 Methodology
Took Python source code as user input
Processed the code using static analysis
Extracted linting messages and scores
Displayed analysis results in the web interface

📊 Results
Successfully identifies syntax errors and style issues
Helps improve code readability and maintainability
Provides real-time feedback to users

💼 Business Value
Helps beginners learn clean coding practices
Saves time during manual code reviews
Can be extended for team-level code quality checks

🗂️ Project Structure
code_review_assistant/
│
├── app.py              # Streamlit application
├── analyzer.py         # Code analysis logic
├── utils.py            # Helper functions
├── requirements.txt    # Project dependencies
├── README.md           # Project documentation

▶️ How to Run the Project
Clone the repository
git clone https://github.com/your-username/code_review_assistant.git
Navigate to the project folder
cd code_review_assistant
Install dependencies
pip install -r requirements.txt
Run the Streamlit app
streamlit run app.py

🚀 Future Improvements
Add support for multiple programming languages
Show code quality score visually
Integrate AI-based code suggestions
