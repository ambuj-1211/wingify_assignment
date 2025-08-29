## Importing libraries and files
import os
from typing import Any, List, Optional, Type

from dotenv import load_dotenv
from pydantic import BaseModel, Field

load_dotenv()
from crewai.tools import BaseTool
# from crewai import Agent, Crew, Task
from crewai_tools import FileReadTool, SerperDevTool
from langchain_community.document_loaders import PyPDFLoader

## Creating search tool
search_tool = SerperDevTool()

## Creating custom pdf reader tool
class FinancialDocumentToolInput(BaseModel):
    """Input schema for Financial Document tool."""
    path: str = Field(..., description="Path to load the financial data.")

class FinancialDocumentTool(BaseTool):
    
    name: str = "financial_document_tool"
    description: str = "Financial document loader tool"
    args_schema: Type[BaseModel] = FinancialDocumentToolInput
    
    async def _run(self, path: str='data/sample.pdf') -> str:
        """Tool to read data from a pdf file from a path

        Args:
            path (str, optional): Path of the pdf file. Defaults to 'data/sample.pdf'.

        Returns:
            str: Full Financial Document file
        """
        
        try:
            docs = PyPDFLoader(file_path=path).load()

            full_report = ""
            for data in docs:
                # Clean and format the financial document data
                content = data.page_content
                
                # Remove extra whitespaces and format properly
                while "\n\n" in content:
                    content = content.replace("\n\n", "\n")
                    
                full_report += content + "\n"
                
            return full_report
        except Exception as e:
            return f"Error reading PDF file: {str(e)}"

## Creating Investment Analysis Tool
class InvestmentTool(BaseTool):
    name: str = "investment_tool"
    description: str = "Tool to analyse investment."
    async def _run(self, financial_document_data):
        # Process and analyze the financial document data
        processed_data = financial_document_data
        
        # Clean up the data format
        i = 0
        while i < len(processed_data):
            if processed_data[i:i+2] == "  ":  # Remove double spaces
                processed_data = processed_data[:i] + processed_data[i+1:]
            else:
                i += 1
                
        # TODO: Implement investment analysis logic here
        return "Investment analysis functionality to be implemented"
## Creating Risk Assessment Tool
class RiskTool(BaseTool):
    name: str = "risk_tool"
    description: str = "tool to analyse risk"
    async def _run(self, financial_document_data):        
        # TODO: Implement risk assessment logic here
        return "Risk assessment functionality to be implemented"