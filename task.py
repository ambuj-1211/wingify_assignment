## Importing libraries and files
from agents import financial_analyst, verifier
from crewai import Task
from tools import FinancialDocumentTool, search_tool

financial_document_tool = FinancialDocumentTool()
## Creating a task to help solve user's query
analyze_financial_document = Task(
    description="""Conduct a thorough analysis of the financial document located at '{file_path}' to address the user's query: {query}

    Your analysis should include:
    1. Extract and interpret key financial metrics (revenue, profit margins, cash flow, debt ratios, etc.)
    2. Identify trends and patterns in the financial data over time
    3. Compare performance against industry benchmarks where possible
    4. Use web search to gather relevant market context and industry analysis
    5. Assess the company's financial health and operational efficiency
    6. Identify both opportunities and potential concerns based on the data
    7. Provide evidence-based insights that directly address the user's specific query

    Maintain professional standards and base all conclusions on factual analysis of the document.""",

    expected_output="""A comprehensive financial analysis report containing:
    
    **Executive Summary**
    - Key findings that directly answer the user's query
    - Overall financial health assessment
    
    **Financial Performance Analysis**
    - Revenue growth and profitability trends
    - Key financial ratios with industry context
    - Cash flow and liquidity position
    - Debt and leverage analysis
    
    **Market Context**
    - Industry trends and competitive positioning
    - Market conditions affecting the business
    - External factors influencing performance
    
    **Key Insights and Recommendations**
    - Evidence-based conclusions from the financial data
    - Professional investment perspective (if applicable)
    - Areas requiring attention or further analysis
    
    **Supporting Data**
    - Relevant financial metrics and calculations
    - Credible sources and market research citations
    - Disclaimers about investment risks and professional advice""",

    agent=financial_analyst,
    tools=[financial_document_tool],
    async_execution=True,
)

## Creating an investment analysis task
investment_analysis = Task(
    description="""Analyze the financial document to provide evidence-based investment insights related to: {query}

    Your investment analysis should:
    1. Evaluate key financial metrics that impact investment potential
    2. Assess company valuation using appropriate methodologies (P/E, DCF, etc.)
    3. Analyze growth prospects and competitive advantages
    4. Research current market conditions and sector trends
    5. Consider risk factors and potential headwinds
    6. Provide balanced perspective on investment merits
    7. Include appropriate disclaimers and risk warnings
    8. Suggest suitable investment approaches based on different risk profiles

    All recommendations must be based on factual analysis and include proper risk disclosures.""",

    expected_output="""Professional Investment Analysis Report:
    
    **Investment Overview**
    - Company/investment summary and business model
    - Current market position and competitive landscape
    
    **Financial Valuation Analysis**
    - Key valuation metrics (P/E, PEG, P/B, EV/EBITDA, etc.)
    - Historical performance vs. industry peers
    - Growth trajectory and sustainability analysis
    
    **Investment Strengths**
    - Competitive advantages and market opportunities
    - Strong financial indicators and positive trends
    - Management quality and strategic positioning
    
    **Risk Factors**
    - Company-specific risks identified in financials
    - Industry and market risks
    - Economic and regulatory considerations
    
    **Investment Recommendations**
    - Suitability for different investor profiles (conservative, moderate, aggressive)
    - Suggested position sizing and portfolio allocation
    - Time horizon considerations
    
    **Important Disclaimers**
    - Investment risks and potential for losses
    - Need for professional financial advice
    - Past performance doesn't guarantee future results""",

    agent=financial_analyst,
    tools=[financial_document_tool],
    async_execution=False,
)

## Creating a risk assessment task
risk_assessment = Task(
    description="""Conduct a thorough risk assessment based on the financial document analysis for: {query}

    Your risk assessment should encompass:
    1. Financial risk analysis (credit, liquidity, market, operational)
    2. Business model and industry-specific risks
    3. Regulatory and compliance risk factors
    4. Market volatility and economic sensitivity analysis
    5. Risk quantification using appropriate metrics (VaR, stress testing, etc.)
    6. Risk mitigation strategies and hedging opportunities
    7. Scenario analysis for different market conditions
    8. Risk-adjusted return calculations where applicable

    Ensure all risk assessments follow institutional risk management standards.""",

    expected_output="""Comprehensive Risk Assessment Report:
    
    **Executive Risk Summary**
    - Overall risk profile classification (Low/Medium/High)
    - Key risk factors requiring immediate attention
    - Risk-adjusted return expectations
    
    **Financial Risk Analysis**
    - Credit risk: Debt levels, coverage ratios, credit ratings
    - Liquidity risk: Cash flow stability, working capital analysis
    - Market risk: Sensitivity to market movements and volatility
    - Operational risk: Business model sustainability, key dependencies
    
    **Quantitative Risk Metrics**
    - Beta coefficient and correlation analysis
    - Standard deviation and downside deviation
    - Maximum drawdown analysis
    - Value-at-Risk (VaR) calculations where applicable
    
    **Scenario Analysis**
    - Base case, optimistic, and pessimistic scenarios
    - Stress test results under adverse conditions
    - Economic sensitivity analysis
    
    **Risk Mitigation Strategies**
    - Diversification recommendations
    - Hedging strategies and instruments
    - Position sizing guidelines
    - Portfolio allocation considerations
    
    **Monitoring and Review**
    - Key risk indicators to track
    - Rebalancing triggers and thresholds
    - Regular review schedule recommendations""",

    agent=financial_analyst,
    tools=[financial_document_tool],
    async_execution=False,
)

    
verification = Task(
    description="""Verify and validate the uploaded financial document to ensure it contains appropriate data for analysis.

    Verification process should include:
    1. Confirm document type and format (10-K, 10-Q, annual report, etc.)
    2. Verify document completeness and readability
    3. Extract document metadata (company name, reporting period, etc.)
    4. Identify key financial sections and data availability
    5. Check for any data quality issues or missing information
    6. Validate that sufficient financial data exists for meaningful analysis
    7. Flag any concerns about document authenticity or completeness

    Provide clear assessment of document suitability for financial analysis.""",
    
    expected_output="""Document Verification Report:
    
    **Document Classification**
    - Document type identified (Annual Report, 10-K, Financial Statements, etc.)
    - Company name and reporting entity
    - Reporting period covered
    - Document format and source validation
    
    **Content Assessment**
    - Financial sections available (Income Statement, Balance Sheet, Cash Flow)
    - Data completeness score (percentage of key metrics available)
    - Document quality and readability assessment
    
    **Data Availability Analysis**
    - Key financial metrics present/missing
    - Historical data availability (number of periods)
    - Supplementary information availability (notes, MD&A, etc.)
    
    **Suitability for Analysis**
    - Overall document quality rating
    - Recommended analysis types based on available data
    - Any limitations or constraints for analysis
    
    **Quality Concerns**
    - Missing or incomplete data sections
    - Potential data integrity issues
    - Recommendations for additional data sources if needed""",

    agent=financial_analyst,
    tools=[financial_document_tool],
    async_execution=False
)