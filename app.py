from flask import Flask, render_template_string, request, send_file
import datetime
import os

app = Flask(__name__)

# Simulated AI Suggestions
def generate_ai_suggestions(skills):
    suggestions = []
    
    if "python" in skills.lower():
        suggestions.append("Consider adding projects using Machine Learning or APIs.")
    if "aws" in skills.lower():
        suggestions.append("Mention specific AWS services like EC2, S3, Lambda.")
    if "communication" not in skills.lower():
        suggestions.append("Add soft skills like communication and teamwork.")
    
    if not suggestions:
        suggestions.append("Add measurable achievements to strengthen your resume.")
    
    return suggestions


HTML_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <title>AI Resume Builder</title>
</head>
<body>
    <h2>AI-Enhanced Resume Builder</h2>
    <form method="POST">
        Name: <input type="text" name="name" required><br><br>
        Email: <input type="email" name="email" required><br><br>
        Skills: <textarea name="skills" required></textarea><br><br>
        Education: <textarea name="education" required></textarea><br><br>
        <button type="submit">Generate Resume</button>
    </form>
    {% if resume %}
        <hr>
        <h3>Generated Resume</h3>
        <pre>{{ resume }}</pre>

        <h3>AI Suggestions</h3>
        <ul>
            {% for s in suggestions %}
                <li>{{ s }}</li>
            {% endfor %}
        </ul>
    {% endif %}
</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def home():
    resume = None
    suggestions = None

    if request.method == "POST":
        name = request.form["name"]
        email = request.form["email"]
        skills = request.form["skills"]
        education = request.form["education"]

        resume = f"""
Name: {name}
Email: {email}

Skills:
{skills}

Education:
{education}

Generated On: {datetime.datetime.now()}
"""

        suggestions = generate_ai_suggestions(skills)

        # Simulated Cloud Storage (Saving Locally)
        with open("stored_resume.txt", "w") as f:
            f.write(resume)

    return render_template_string(HTML_TEMPLATE, resume=resume, suggestions=suggestions)


if __name__ == "__main__":
    app.run(debug=True)