# Financial Document Analyzer - Debug Assignment

## Project Overview
A comprehensive financial document analysis system that processes corporate reports, financial statements, and investment documents using AI-powered analysis agents.

## Getting Started

### Install Required Libraries
```sh
pip install -r requirement.txt
```

### Sample Document
The system analyzes financial documents like Tesla's Q2 2025 financial update.

**To add Tesla's financial document:**
1. Download the Tesla Q2 2025 update from: https://www.tesla.com/sites/default/files/downloads/TSLA-Q2-2025-Update.pdf
2. Save it as `data/sample.pdf` in the project directory
3. Or upload any financial PDF through the API endpoint

**Note:** Current `data/sample.pdf` is a placeholder - replace with actual Tesla financial document for proper testing.

# You're All Not Set!
🐛 **Debug Mode Activated!** The project has bugs waiting to be squashed - your mission is to fix them and bring it to life.

# Bugs I found:
### Dependency issue:
- Firstly there were dependency issues, so I fixed them by keeping the version of the crewai intact as it was mentioned there and removing the version of all the other dependencies.
- Further I found that I was downloading the wrong version of crewai-tools so I corrected and specified the version.
- The newer verison of crewai-tools was not having the SerperDevTool class in it.
- Most of the prompts in the task.py file were wrong and negetive so I corrected them to make a responsible AI agent.
### Bugs in `tools.py`
- The tools were not subclassing the BaseTool class of the crewai tools. So I added BaseTool class for inheritence.
- For loading the pdf file the tool was using some dummy value, I used langchain's pypdf loader.
- In tools.py I imported the BaseTool class and also the BaseModel class from the pydantic for serialization.
- I also created the input schema for my file upload tool.
### Bugs in `task.py`
- In the tasks file the tools name inside each task was wrong, so I first instanciated the tool in the file and then called that tool inside the tasks.
- Same in agents the tool was not instanciated, so I corrected it and use the tool object in each agent.
- I enabled the async execution in the task because I was using the crewai.kickoff_async in the main file.
### Bugs in `agent.py`
- The llm name inside the agent.py file was dummy I put the gpt-4 in place of llm.
- In the agents file the agent module was not imported correctly so I corrected it first. The llm name was not correct so I put the gpt-4 there.
- I also corrected the prompts in each agent.
### Bugs in `main.py`
- Most of the things were correct in main.py, I just put the run crew function inside the /analyze endpoint function for clarity i used the kickoff_async function instead of the normal kickoff function.
- I passed the file path inside the kickoff_async's input dictionary, to consider the file path.
- Removed the `if name == __main__` condition for runnign it directly from the terminal.

# API Documentation:
- `GET /`
    - Description: Check if the API service is running and healthy.
    - Request `GET /`
    - Response ```json
            {
        "message": "Financial Document Analyzer API is running"
        }```
    - Status Code `200 OK - Service is running successfully`
- `POST /analyze`: 
    - Description: Upload a PDF financial document and receive comprehensive AI-powered analysis including investment insights, risk assessment, and financial recommendations.
    - Request: `Content-Type: multipart/form-data`
    - Parameters:
    ```table
        Parameter Type    Required   Description  
        file      File    ✅ Yes     PDF financial document to analyze (max size: typically 10MB)
        query     String  ❌ No       Specific analysis query or question (default: "Analyze this financial document for investment insights")
    ```

# Set up the changes:
- create virtual environment using `uv venv --python3.12`
- install the modules using `uv pip install -r requirements.txt`
- run the api using `uvicorn main:app --port 8000 --reload`
- you can test it on postman.

## Debugging Instructions

1. **Identify the Bug**: Carefully read the code in each file and understand the expected behavior. There is a bug in each line of code. So be careful.
2. **Fix the Bug**: Implement the necessary changes to fix the bug.
3. **Test the Fix**: Run the project and verify that the bug is resolved.
4. **Repeat**: Continue this process until all bugs are fixed.

## Expected Features
- Upload financial documents (PDF format)
- AI-powered financial analysis
- Investment recommendations
- Risk assessment
- Market insights
