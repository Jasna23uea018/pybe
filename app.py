import streamlit as st
import ollama
import ast
import re
import zipfile
import os
import json


# ==================================================
# PAGE SETTINGS
# ==================================================

st.set_page_config(
    page_title="AI Coding Agent",
    page_icon="🤖",
    layout="wide"
)


# ==================================================
# PERSISTENT PROJECT HISTORY
# ==================================================

HISTORY_FILE = "project_history.json"


def load_project_history():
    if os.path.exists(HISTORY_FILE):
        try:
            with open(HISTORY_FILE, "r", encoding="utf-8") as file:
                history = json.load(file)

            if isinstance(history, list):
                return history

        except (json.JSONDecodeError, OSError):
            pass

    return []


def save_project_history(history):
    try:
        with open(HISTORY_FILE, "w", encoding="utf-8") as file:
            json.dump(history, file, indent=4)
    except OSError:
        pass


# ==================================================
# SESSION STATE
# ==================================================

if "project_history" not in st.session_state:
    st.session_state.project_history = load_project_history()


# ==================================================
# CUSTOM UI
# ==================================================

st.markdown("""
<style>

.main-title {
    font-size: 42px;
    font-weight: bold;
    text-align: center;
    margin-bottom: 5px;
}

.subtitle {
    text-align: center;
    font-size: 18px;
    color: gray;
    margin-bottom: 30px;
}

</style>
""", unsafe_allow_html=True)


# ==================================================
# HEADER
# ==================================================

st.markdown(
    '<div class="main-title">🤖 AI Coding Agent</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'Your AI-powered assistant for coding, debugging, testing, '
    'and project building.'
    '</div>',
    unsafe_allow_html=True
)


# ==================================================
# SIDEBAR
# ==================================================

with st.sidebar:

    st.header("🤖 AI Coding Agent")

    st.write(
        "Choose what you want the AI assistant to do."
    )

    st.divider()

    st.info(
        "💡 Powered by Ollama\n\n"
        "Model: Qwen 2.5 Coder"
    )

    st.divider()

    st.subheader("📜 Project History")

    if st.session_state.project_history:

        for project_name in reversed(
            st.session_state.project_history
        ):

            st.write("• " + project_name)

    else:

        st.caption(
            "No projects created yet."
        )

    st.divider()

    if st.button(
        "🗑️ Clear History",
        use_container_width=True
    ):

        st.session_state.project_history = []

        save_project_history(
            st.session_state.project_history
        )

        st.success(
            "History cleared."
        )


# ==================================================
# MENU
# ==================================================

option = st.selectbox(
    "Choose an action",
    [
        "Generate Code",
        "Explain Code",
        "Debug Code",
        "Generate Tests",
        "Check Code",
        "Code Review",
        "Run Safe Test",
        "AI Coding Plan",
        "Project Builder",
        "🤖 Full AI Agent"
    ]
)


# ==================================================
# 1. GENERATE CODE
# ==================================================

if option == "Generate Code":

    st.header("💻 Generate Code")

    st.write(
        "Describe what you want to build and the AI will generate Python code."
    )

    request = st.text_area(
        "What code do you want to generate?",
        height=200,
        placeholder="Example: Create a Python calculator"
    )

    if st.button(
        "🚀 Generate Code",
        use_container_width=True
    ):

        if request:

            with st.spinner("Generating code..."):

                response = ollama.chat(
                    model="qwen2.5-coder:3b",
                    messages=[
                        {
                            "role": "user",
                            "content": (
                                "You are a Python coding assistant.\n\n"
                                "Generate Python code for:\n\n"
                                + request
                                + "\n\n"
                                "Give:\n"
                                "1. Complete Python code\n"
                                "2. Simple explanation\n"
                                "3. Important points\n\n"
                                "Keep everything beginner-friendly."
                            )
                        }
                    ]
                )

            st.subheader("💻 Generated Code")

            st.write(
                response["message"]["content"]
            )

        else:

            st.warning(
                "Please describe the code you want."
            )


# ==================================================
# 2. EXPLAIN CODE
# ==================================================

elif option == "Explain Code":

    st.header("📖 Explain Code")

    code = st.text_area(
        "Paste your Python code here",
        height=250,
        placeholder="Paste code to explain..."
    )

    if st.button(
        "📖 Explain Code",
        use_container_width=True
    ):

        if code:

            with st.spinner("Analyzing code..."):

                response = ollama.chat(
                    model="qwen2.5-coder:3b",
                    messages=[
                        {
                            "role": "user",
                            "content": (
                                "Explain this Python code "
                                "in simple beginner-friendly language.\n\n"
                                "Explain:\n"
                                "1. What the code does\n"
                                "2. Important lines\n"
                                "3. How the code works\n\n"
                                + code
                            )
                        }
                    ]
                )

            st.subheader("📖 Code Explanation")

            st.write(
                response["message"]["content"]
            )

        else:

            st.warning(
                "Please paste some Python code."
            )


# ==================================================
# 3. DEBUG CODE
# ==================================================

elif option == "Debug Code":

    st.header("🐛 Debug Code")

    code = st.text_area(
        "Paste your Python code here",
        height=250,
        placeholder="Paste code that has an error..."
    )

    if st.button(
        "🔧 Debug Code",
        use_container_width=True
    ):

        if code:

            with st.spinner("Finding and fixing problems..."):

                response = ollama.chat(
                    model="qwen2.5-coder:3b",
                    messages=[
                        {
                            "role": "user",
                            "content": (
                                "You are a Python debugging assistant.\n\n"
                                "Analyze this code:\n\n"
                                + code
                                + "\n\n"
                                "Give:\n\n"
                                "1. ERROR\n"
                                "Identify the problem.\n\n"
                                "2. WHY IT HAPPENS\n"
                                "Explain the reason.\n\n"
                                "3. FIXED CODE\n"
                                "Provide corrected Python code.\n\n"
                                "4. EXPLANATION\n"
                                "Explain the fix simply."
                            )
                        }
                    ]
                )

            st.subheader("🐛 Debug Result")

            st.write(
                response["message"]["content"]
            )

        else:

            st.warning(
                "Please paste some Python code."
            )


# ==================================================
# 4. GENERATE TESTS
# ==================================================

elif option == "Generate Tests":

    st.header("🧪 Generate Tests")

    code = st.text_area(
        "Paste your Python code here",
        height=250,
        placeholder="Paste code for which you want test cases..."
    )

    if st.button(
        "🧪 Generate Tests",
        use_container_width=True
    ):

        if code:

            with st.spinner("Creating test cases..."):

                response = ollama.chat(
                    model="qwen2.5-coder:3b",
                    messages=[
                        {
                            "role": "user",
                            "content": (
                                "You are a Python testing assistant.\n\n"
                                "Create test cases for this code:\n\n"
                                + code
                                + "\n\n"
                                "Include:\n"
                                "1. Normal test cases\n"
                                "2. Edge cases\n"
                                "3. Invalid input cases\n\n"
                                "Explain each test simply."
                            )
                        }
                    ]
                )

            st.subheader("🧪 Generated Tests")

            st.write(
                response["message"]["content"]
            )

        else:

            st.warning(
                "Please paste some Python code."
            )


# ==================================================
# 5. CHECK CODE
# ==================================================

elif option == "Check Code":

    st.header("🔍 Check Code")

    code = st.text_area(
        "Paste your Python code here",
        height=250,
        placeholder="Paste Python code to check..."
    )

    if st.button(
        "🔍 Check Code",
        use_container_width=True
    ):

        if code:

            try:

                ast.parse(code)

                st.success(
                    "✅ No syntax errors found!"
                )

                st.info(
                    "The Python syntax is valid."
                )

            except SyntaxError as error:

                st.error(
                    "❌ Syntax error found."
                )

                st.write(
                    "Error: " + str(error.msg)
                )

                st.write(
                    "Line: " + str(error.lineno)
                )

                st.subheader(
                    "🤖 AI Fix"
                )

                with st.spinner(
                    "AI is fixing the syntax error..."
                ):

                    response = ollama.chat(
                        model="qwen2.5-coder:3b",
                        messages=[
                            {
                                "role": "user",
                                "content": (
                                    "Fix the syntax error in this Python code.\n\n"
                                    + code
                                    + "\n\n"
                                    "Return corrected Python code "
                                    "inside a Python code block."
                                )
                            }
                        ]
                    )

                result = response["message"]["content"]

                code_match = re.search(
                    r"```(?:python)?\s*(.*?)```",
                    result,
                    re.DOTALL
                )

                if code_match:

                    fixed_code = code_match.group(1).strip()

                    try:

                        ast.parse(fixed_code)

                        st.success(
                            "✅ AI-generated fix passed syntax validation."
                        )

                        st.code(
                            fixed_code,
                            language="python"
                        )

                    except SyntaxError:

                        st.warning(
                            "The AI-generated fix still contains "
                            "a syntax error."
                        )

                else:

                    st.write(result)

        else:

            st.warning(
                "Please paste some Python code."
            )


# ==================================================
# 6. CODE REVIEW
# ==================================================

elif option == "Code Review":

    st.header("📝 Code Review")

    code = st.text_area(
        "Paste your Python code here",
        height=250,
        placeholder="Paste the code you want to review..."
    )

    if st.button(
        "🔍 Review Code",
        use_container_width=True
    ):

        if code:

            with st.spinner("Reviewing your code..."):

                response = ollama.chat(
                    model="qwen2.5-coder:3b",
                    messages=[
                        {
                            "role": "user",
                            "content": (
                                "You are a Python code review assistant.\n\n"
                                "Review the following Python code:\n\n"
                                + code
                                + "\n\n"
                                "Give a beginner-friendly code quality report.\n\n"
                                "Use exactly these sections:\n\n"
                                "CODE QUALITY\n"
                                "Explain whether the code is clear and readable.\n\n"
                                "READABILITY\n"
                                "Check variable names, formatting, and simplicity.\n\n"
                                "ERROR HANDLING\n"
                                "Check whether possible errors are handled properly.\n\n"
                                "EFFICIENCY\n"
                                "Mention any unnecessary or inefficient operations.\n\n"
                                "PROBLEMS\n"
                                "List possible bugs or poor coding practices.\n\n"
                                "IMPROVEMENTS\n"
                                "Give practical suggestions to improve the code.\n\n"
                                "IMPROVED CODE\n"
                                "Provide a cleaner version of the code.\n\n"
                                "Keep everything simple and beginner-friendly."
                            )
                        }
                    ]
                )

            st.subheader(
                "🔍 Code Quality Report"
            )

            st.write(
                response["message"]["content"]
            )

        else:

            st.warning(
                "Please paste some Python code."
            )


# ==================================================
# 7. RUN SAFE TEST
# ==================================================

elif option == "Run Safe Test":

    st.header("🛡️ Run Safe Test")

    st.warning(
        "Only syntax validation is performed. "
        "AI-generated code is not executed."
    )

    code = st.text_area(
        "Paste your Python code here",
        height=250,
        placeholder="Paste simple Python code to test..."
    )

    if st.button(
        "🛡️ Run Safe Test",
        use_container_width=True
    ):

        if code:

            try:

                ast.parse(code)

                st.success(
                    "✅ Code passed the syntax check!"
                )

                st.info(
                    "The code is syntactically valid. "
                    "Actual execution is disabled."
                )

                st.subheader(
                    "📋 Code Being Tested"
                )

                st.code(
                    code,
                    language="python"
                )

            except SyntaxError as error:

                st.error(
                    "❌ Code contains a syntax error."
                )

                st.write(
                    "Error: " + str(error.msg)
                )

                st.write(
                    "Line: " + str(error.lineno)
                )

        else:

            st.warning(
                "Please paste some Python code."
            )


# ==================================================
# 8. AI CODING PLAN
# ==================================================

elif option == "AI Coding Plan":

    st.header("🧠 AI Coding Plan")

    request = st.text_area(
        "Describe the project you want to build",
        height=200,
        placeholder="Example: Create a Python calculator application"
    )

    if st.button(
        "🧠 Create Coding Plan",
        use_container_width=True
    ):

        if request:

            with st.spinner("Creating development plan..."):

                response = ollama.chat(
                    model="qwen2.5-coder:3b",
                    messages=[
                        {
                            "role": "user",
                            "content": (
                                "You are an AI software development assistant.\n\n"
                                "Create a simple coding plan for this project:\n\n"
                                + request
                                + "\n\n"
                                "Give the plan using these sections:\n\n"
                                "1. PROJECT GOAL\n"
                                "2. REQUIREMENTS\n"
                                "3. DEVELOPMENT STEPS\n"
                                "4. FILES NEEDED\n"
                                "5. TECHNOLOGIES\n"
                                "6. TESTING PLAN\n\n"
                                "Keep the plan simple and beginner-friendly."
                            )
                        }
                    ]
                )

            st.subheader(
                "🧠 AI Coding Plan"
            )

            st.write(
                response["message"]["content"]
            )

        else:

            st.warning(
                "Please describe the project you want to build."
            )


# ==================================================
# 9. PROJECT BUILDER
# ==================================================

elif option == "Project Builder":

    st.header("🚀 Project Builder")

    st.write(
        "Generate a complete multi-file Python project."
    )

    project = st.text_area(
        "Describe the project you want to build",
        height=200,
        placeholder="Example: Build a Python student management system"
    )

    if st.button(
        "🚀 Build Project",
        use_container_width=True
    ):

        if project:

            if project not in st.session_state.project_history:

                st.session_state.project_history.append(
                    project
                )

                save_project_history(
                    st.session_state.project_history
                )

            with st.spinner(
                "AI is building your project..."
            ):

                response = ollama.chat(
                    model="qwen2.5-coder:3b",
                    messages=[
                        {
                            "role": "user",
                            "content": (
                                "You are an AI software development agent.\n\n"
                                "The user wants to build this project:\n\n"
                                + project
                                + "\n\n"
                                "Create a simple beginner-friendly multi-file "
                                "Python project.\n\n"

                                "Use exactly this format:\n\n"

                                "PROJECT PLAN\n"
                                "Briefly explain the project.\n\n"

                                "FILE STRUCTURE\n"
                                "Show the files required.\n\n"

                                "FILE: main.py\n"
                                "```python\n"
                                "# code here\n"
                                "```\n\n"

                                "FILE: utils.py\n"
                                "```python\n"
                                "# code here\n"
                                "```\n\n"

                                "FILE: README.md\n"
                                "```text\n"
                                "# project documentation\n"
                                "```\n\n"

                                "IMPORTANT:\n"
                                "- Generate complete starter code.\n"
                                "- Keep the project simple.\n"
                                "- Use only necessary files.\n"
                                "- Do not use file paths outside the project.\n"
                                "- Make sure Python code is syntactically correct."
                            )
                        }
                    ]
                )

            result = response["message"]["content"]

            st.subheader(
                "🚀 Generated Project"
            )

            st.write(result)

            file_pattern = (
                r"FILE:\s*([A-Za-z0-9_.-]+)\s*\n"
                r"```(?:python|text)?\s*(.*?)```"
            )

            files = re.findall(
                file_pattern,
                result,
                re.DOTALL
            )

            if files:

                st.subheader(
                    "🔍 Project Validation"
                )

                fixed_files = []

                for filename, content in files:

                    content = content.strip()

                    if filename.endswith(".py"):

                        try:

                            ast.parse(content)

                            st.success(
                                "✅ " + filename +
                                " passed the syntax check."
                            )

                            fixed_files.append(
                                (filename, content)
                            )

                        except SyntaxError as error:

                            st.error(
                                "❌ Syntax error found in "
                                + filename
                            )

                            st.write(
                                "Error: " + str(error.msg)
                            )

                            st.write(
                                "Line: " + str(error.lineno)
                            )

                            with st.spinner(
                                "AI is fixing " + filename + "..."
                            ):

                                fix_response = ollama.chat(
                                    model="qwen2.5-coder:3b",
                                    messages=[
                                        {
                                            "role": "user",
                                            "content": (
                                                "Fix the syntax error in "
                                                "this Python code.\n\n"
                                                "FILE:\n"
                                                + filename
                                                + "\n\n"
                                                "CODE:\n"
                                                + content
                                                + "\n\n"
                                                "ERROR:\n"
                                                + str(error.msg)
                                                + "\n\n"
                                                "Return ONLY the complete "
                                                "corrected Python code "
                                                "inside a Python code block."
                                            )
                                        }
                                    ]
                                )

                            fixed_result = (
                                fix_response["message"]["content"]
                            )

                            fixed_match = re.search(
                                r"```(?:python)?\s*(.*?)```",
                                fixed_result,
                                re.DOTALL
                            )

                            if fixed_match:

                                fixed_code = (
                                    fixed_match.group(1).strip()
                                )

                                try:

                                    ast.parse(fixed_code)

                                    st.success(
                                        "🔧 AI successfully fixed "
                                        + filename
                                    )

                                    fixed_files.append(
                                        (
                                            filename,
                                            fixed_code
                                        )
                                    )

                                except SyntaxError:

                                    st.error(
                                        "❌ AI fix still contains "
                                        "a syntax error."
                                    )

                    else:

                        fixed_files.append(
                            (filename, content)
                        )

                # ==========================================
                # GENERATE TESTS
                # ==========================================

                st.subheader(
                    "🧪 AI Test Generation"
                )

                python_files = ""

                for filename, content in fixed_files:

                    if filename.endswith(".py"):

                        python_files += (
                            "\n\nFILE: "
                            + filename
                            + "\n"
                            + content
                        )

                if python_files:

                    with st.spinner(
                        "Generating tests..."
                    ):

                        test_response = ollama.chat(
                            model="qwen2.5-coder:3b",
                            messages=[
                                {
                                    "role": "user",
                                    "content": (
                                        "You are a Python testing assistant.\n\n"
                                        "Generate a simple pytest test file "
                                        "for this project.\n\n"
                                        "PROJECT:\n"
                                        + project
                                        + "\n\n"
                                        "PYTHON FILES:\n"
                                        + python_files
                                        + "\n\n"
                                        "Include normal, edge, and invalid "
                                        "input cases when appropriate.\n\n"
                                        "Return ONLY test code inside a "
                                        "Python code block."
                                    )
                                }
                            ]
                        )

                    test_result = (
                        test_response["message"]["content"]
                    )

                    test_match = re.search(
                        r"```(?:python)?\s*(.*?)```",
                        test_result,
                        re.DOTALL
                    )

                    if test_match:

                        test_code = (
                            test_match.group(1).strip()
                        )

                        try:

                            ast.parse(test_code)

                            fixed_files.append(
                                (
                                    "test_main.py",
                                    test_code
                                )
                            )

                            st.success(
                                "✅ test_main.py passed "
                                "the syntax check."
                            )

                        except SyntaxError:

                            st.warning(
                                "⚠️ Generated test file contains "
                                "a syntax error."
                            )

                # ==========================================
                # PROJECT FILES
                # ==========================================

                st.subheader(
                    "📁 Project Files"
                )

                for filename, content in fixed_files:

                    with st.expander(
                        "📄 " + filename
                    ):

                        st.code(
                            content,
                            language="python"
                            if filename.endswith(".py")
                            else "text"
                        )

                        st.download_button(
                            label="⬇️ Download " + filename,
                            data=content,
                            file_name=filename,
                            mime="text/plain",
                            key="builder_" + filename
                        )

                # ==========================================
                # ZIP
                # ==========================================

                os.makedirs(
                    "generated_projects",
                    exist_ok=True
                )

                project_name = re.sub(
                    r"[^a-zA-Z0-9]+",
                    "_",
                    project.strip()
                ).strip("_").lower()

                project_name = project_name[:50]

                if not project_name:

                    project_name = "ai_project"

                zip_path = os.path.join(
                    "generated_projects",
                    project_name + ".zip"
                )

                with zipfile.ZipFile(
                    zip_path,
                    "w",
                    zipfile.ZIP_DEFLATED
                ) as zip_file:

                    for filename, content in fixed_files:

                        zip_file.writestr(
                            filename,
                            content
                        )

                st.subheader(
                    "📦 Download Complete Project"
                )

                st.info(
                    "📁 Saved as: " + zip_path
                )

                with open(
                    zip_path,
                    "rb"
                ) as zip_file:

                    st.download_button(
                        label="⬇️ Download Project ZIP",
                        data=zip_file,
                        file_name=project_name + ".zip",
                        mime="application/zip",
                        key="project_builder_zip"
                    )

            else:

                st.warning(
                    "No project files were detected."
                )

        else:

            st.warning(
                "Please describe the project you want to build."
            )


# ==================================================
# 10. FULL AI CODING AGENT
# ==================================================

elif option == "🤖 Full AI Agent":

    st.header("🤖 Full AI Coding Agent")

    st.write(
        "The AI agent automatically plans, builds, checks, "
        "fixes, tests, and packages your project."
    )

    project = st.text_area(
        "Describe the project you want the AI agent to build",
        height=200,
        placeholder="Example: Create a Python calculator application"
    )

    if st.button(
        "🚀 Start AI Agent",
        use_container_width=True
    ):

        if project:

            if project not in st.session_state.project_history:

                st.session_state.project_history.append(
                    project
                )

                save_project_history(
                    st.session_state.project_history
                )

            st.subheader(
                "🧠 AI Agent Workflow"
            )

            # ==========================================
            # STEP 1 - PLAN
            # ==========================================

            st.write(
                "1️⃣ Creating project plan..."
            )

            with st.spinner(
                "AI is creating the project plan..."
            ):

                plan_response = ollama.chat(
                    model="qwen2.5-coder:3b",
                    messages=[
                        {
                            "role": "user",
                            "content": (
                                "Create a simple development plan for "
                                "this Python project:\n\n"
                                + project
                                + "\n\n"
                                "Include:\n"
                                "- Project goal\n"
                                "- Requirements\n"
                                "- Files needed\n"
                                "- Development steps\n"
                                "- Testing plan"
                            )
                        }
                    ]
                )

            plan = plan_response["message"]["content"]

            st.success(
                "✅ Project plan created"
            )

            with st.expander(
                "🧠 View AI Plan"
            ):

                st.write(plan)

            # ==========================================
            # STEP 2 - GENERATE
            # ==========================================

            st.write(
                "2️⃣ Generating project files..."
            )

            with st.spinner(
                "AI is generating project files..."
            ):

                project_response = ollama.chat(
                    model="qwen2.5-coder:3b",
                    messages=[
                        {
                            "role": "user",
                            "content": (
                                "You are an AI coding agent.\n\n"
                                "Build this project:\n\n"
                                + project
                                + "\n\n"
                                "Generate a beginner-friendly "
                                "Python project.\n\n"

                                "Use exactly this format:\n\n"

                                "FILE: main.py\n"
                                "```python\n"
                                "# code\n"
                                "```\n\n"

                                "FILE: README.md\n"
                                "```text\n"
                                "# documentation\n"
                                "```\n\n"

                                "Rules:\n"
                                "- Generate complete starter code.\n"
                                "- Keep the project simple.\n"
                                "- Make Python code syntactically correct.\n"
                                "- Do not use external file paths."
                            )
                        }
                    ]
                )

            project_result = (
                project_response["message"]["content"]
            )

            # ==========================================
            # PARSE AI-GENERATED PROJECT FILES
            # ==========================================

            # Qwen may put the FILE: label either BEFORE the code fence
            # or INSIDE the code block as a comment such as:
            #   # FILE: main.py
            # This parser supports both formats.

            files = []

            # First handle the common case where FILE: is inside each
            # Markdown code block.
            code_blocks = re.findall(
                r"```([^\r\n`]*)\r?\n(.*?)```",
                project_result,
                re.DOTALL
            )

            for language, content in code_blocks:
                filename_match = re.search(
                    r"(?:^|\n)\s*(?:#|<!--)\s*FILE:\s*([^\r\n`]+)",
                    content,
                    re.IGNORECASE
                )

                filename = None

                if filename_match:
                    filename = filename_match.group(1).strip()
                    # Remove the FILE label from the actual file content.
                    content = re.sub(
                        r"^\s*(?:#|<!--)\s*FILE:\s*[^\r\n`]+\s*(?:-->\s*)?\r?\n?",
                        "",
                        content,
                        count=1,
                        flags=re.IGNORECASE
                    )
                else:
                    language_lower = language.strip().lower()
                    if language_lower in ("python", "py"):
                        filename = "main.py"
                    elif language_lower in ("markdown", "md", "text"):
                        filename = "README.md"

                if filename:
                    files.append((filename, content.strip()))

            # Fallback for the format where FILE: appears immediately
            # before a code fence.
            if not files:
                file_pattern = (
                    r"FILE:\s*([^`\r\n]+?)\s*(?:\r?\n)\s*```[^\r\n]*\r?\n(.*?)```"
                )

                files = re.findall(
                    file_pattern,
                    project_result,
                    re.DOTALL | re.IGNORECASE
                )

                files = [
                    (filename.strip(), content.strip())
                    for filename, content in files
                    if filename.strip()
                ]

            if not files:
                python_blocks = re.findall(
                    r"```(?:python|py)\s*\n?(.*?)```",
                    project_result,
                    re.DOTALL | re.IGNORECASE
                )

                if python_blocks:
                    files = [
                        ("main.py", python_blocks[0])
                    ]

                    # If there is a text/markdown block, also keep it
                    # as README.md.
                    text_blocks = re.findall(
                        r"```(?:text|markdown|md)\s*\n?(.*?)```",
                        project_result,
                        re.DOTALL | re.IGNORECASE
                    )

                    if text_blocks:
                        files.append(
                            ("README.md", text_blocks[0])
                        )

            if not files:

                st.error(
                    "❌ The AI did not generate project files."
                )

                with st.expander("🔍 AI response (debug)"):
                    st.code(project_result)

            else:

                st.success(
                    "✅ Project files generated"
                )

                # ==========================================
                # STEP 3 - VALIDATE
                # ==========================================

                st.write(
                    "3️⃣ Checking Python files..."
                )

                valid_files = []

                for filename, content in files:

                    content = content.strip()

                    if filename.endswith(".py"):

                        try:

                            ast.parse(content)

                            st.success(
                                "✅ " + filename +
                                " passed syntax validation."
                            )

                            valid_files.append(
                                (filename, content)
                            )

                        except SyntaxError as error:

                            st.warning(
                                "⚠️ " + filename +
                                " contains a syntax error."
                            )

                            st.write(
                                "Error: " + str(error.msg)
                            )

                            st.write(
                                "Line: " + str(error.lineno)
                            )

                            with st.spinner(
                                "AI is fixing " + filename + "..."
                            ):

                                fix_response = ollama.chat(
                                    model="qwen2.5-coder:3b",
                                    messages=[
                                        {
                                            "role": "user",
                                            "content": (
                                                "Fix this Python syntax error.\n\n"
                                                "FILE:\n"
                                                + filename
                                                + "\n\n"
                                                "CODE:\n"
                                                + content
                                                + "\n\n"
                                                "ERROR:\n"
                                                + str(error.msg)
                                                + "\n\n"
                                                "Return ONLY the corrected "
                                                "Python code inside a code block."
                                            )
                                        }
                                    ]
                                )

                            fix_result = (
                                fix_response["message"]["content"]
                            )

                            fix_match = re.search(
                                r"```(?:python)?\s*(.*?)```",
                                fix_result,
                                re.DOTALL
                            )

                            if fix_match:

                                fixed_code = (
                                    fix_match.group(1).strip()
                                )

                                try:

                                    ast.parse(fixed_code)

                                    st.success(
                                        "🔧 " + filename +
                                        " was successfully fixed."
                                    )

                                    valid_files.append(
                                        (
                                            filename,
                                            fixed_code
                                        )
                                    )

                                except SyntaxError:

                                    st.error(
                                        "❌ AI could not fix "
                                        + filename
                                    )

                    else:

                        valid_files.append(
                            (filename, content)
                        )

                # ==========================================
                # STEP 4 - TESTS
                # ==========================================

                st.write(
                    "4️⃣ Generating tests..."
                )

                python_code = ""

                for filename, content in valid_files:

                    if filename.endswith(".py"):

                        python_code += (
                            "\n\nFILE: "
                            + filename
                            + "\n"
                            + content
                        )

                if python_code:

                    with st.spinner(
                        "AI is generating test cases..."
                    ):

                        test_response = ollama.chat(
                            model="qwen2.5-coder:3b",
                            messages=[
                                {
                                    "role": "user",
                                    "content": (
                                        "Generate simple pytest tests "
                                        "for this Python project.\n\n"
                                        "PROJECT:\n"
                                        + project
                                        + "\n\n"
                                        "CODE:\n"
                                        + python_code
                                        + "\n\n"
                                        "Include normal and edge cases.\n"
                                        "Return ONLY Python test code "
                                        "inside a code block."
                                    )
                                }
                            ]
                        )

                    test_result = (
                        test_response["message"]["content"]
                    )

                    test_match = re.search(
                        r"```(?:python)?\s*(.*?)```",
                        test_result,
                        re.DOTALL
                    )

                    if test_match:

                        test_code = (
                            test_match.group(1).strip()
                        )

                        try:

                            ast.parse(test_code)

                            valid_files.append(
                                (
                                    "test_main.py",
                                    test_code
                                )
                            )

                            st.success(
                                "✅ Tests generated successfully."
                            )

                        except SyntaxError:

                            st.warning(
                                "⚠️ Generated tests contain "
                                "a syntax error."
                            )

                    else:

                        st.warning(
                            "The AI did not generate tests."
                        )

                # ==========================================
                # STEP 5 - SAVE PROJECT
                # ==========================================

                st.write(
                    "5️⃣ Creating project ZIP..."
                )

                # Create generated_projects folder
                os.makedirs(
                    "generated_projects",
                    exist_ok=True
                )

                # Create safe project name
                project_name = re.sub(
                    r"[^a-zA-Z0-9]+",
                    "_",
                    project.strip()
                ).strip("_").lower()

                # Limit project name
                project_name = project_name[:50]

                # Default name
                if not project_name:

                    project_name = "ai_project"

                # ZIP path
                zip_path = os.path.join(
                    "generated_projects",
                    project_name + ".zip"
                )

                # Create ZIP
                with zipfile.ZipFile(
                    zip_path,
                    "w",
                    zipfile.ZIP_DEFLATED
                ) as zip_file:

                    for filename, content in valid_files:

                        zip_file.writestr(
                            filename,
                            content
                        )

                st.success(
                    "🎉 AI Coding Agent completed the workflow!"
                )

                st.info(
                    "📁 Project saved as: "
                    + zip_path
                )

                # ==========================================
                # DOWNLOAD
                # ==========================================

                st.subheader(
                    "📦 Complete AI-Generated Project"
                )

                with open(
                    zip_path,
                    "rb"
                ) as zip_file:

                    st.download_button(
                        label="⬇️ Download AI Project ZIP",
                        data=zip_file,
                        file_name=project_name + ".zip",
                        mime="application/zip",
                        key="full_agent_zip"
                    )

                # ==========================================
                # GENERATED FILES
                # ==========================================

                st.subheader(
                    "📁 Generated Files"
                )

                for filename, content in valid_files:

                    with st.expander(
                        "📄 " + filename
                    ):

                        if filename.endswith(".py"):

                            st.code(
                                content,
                                language="python"
                            )

                        else:

                            st.code(
                                content,
                                language="text"
                            )

        else:

            st.warning(
                "Please describe the project you want to build."
            )