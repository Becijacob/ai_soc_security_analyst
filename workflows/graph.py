# workflows/graph.py

from typing import TypedDict

from dotenv import load_dotenv

from langchain_openai import ChatOpenAI
from langchain_openai import OpenAIEmbeddings

from langchain_chroma import Chroma

from langgraph.graph import StateGraph, END

# -----------------------------------
# Load Environment
# -----------------------------------

load_dotenv()

# -----------------------------------
# Initialize LLM
# -----------------------------------

llm = ChatOpenAI(
    model="gpt-3.5-turbo",
    temperature=0
)

# -----------------------------------
# Initialize Vector DB
# -----------------------------------

embedding = OpenAIEmbeddings()

vectordb = Chroma(
    persist_directory="vector_db",
    embedding_function=embedding
)

# -----------------------------------
# Workflow State
# -----------------------------------

class AgentState(TypedDict):

    user_question: str

    conversation_history: str

    log_result: str

    threat_result: str

    rag_result: str

    final_report: str

# -----------------------------------
# Log Agent
# -----------------------------------

def log_agent(state: AgentState):

    with open("logs/security_logs.txt", "r") as file:

        logs = file.read()

    return {
        "log_result": logs
    }

# -----------------------------------
# Threat Detection Agent
# -----------------------------------

def threat_detection_agent(state: AgentState):

    logs = state["log_result"]

    findings = []

    if "brute force" in logs.lower():

        findings.append(
            "Brute force attack indicators detected"
        )

    if "privilege escalation" in logs.lower():

        findings.append(
            "Privilege escalation attempt detected"
        )

    if "malware" in logs.lower():

        findings.append(
            "Potential malware activity detected"
        )

    if "unauthorized access" in logs.lower():

        findings.append(
            "Unauthorized access attempt identified"
        )

    if "mfa failures" in logs.lower():

        findings.append(
            "Multiple MFA failures detected"
        )

    if "account locked" in logs.lower():

        findings.append(
            "Suspicious account lock activity detected"
        )

    return {
        "threat_result":
            "\n".join(findings)
    }

# -----------------------------------
# RAG Agent
# -----------------------------------

def rag_agent(state: AgentState):

    docs = vectordb.similarity_search(
        state["user_question"],
        k=2
    )

    knowledge = "\n".join([
        doc.page_content for doc in docs
    ])

    return {
        "rag_result": knowledge
    }

# -----------------------------------
# RCA Agent
# -----------------------------------

def rca_agent(state: AgentState):

    prompt = f"""
You are a senior SOC security analyst.

You maintain memory of previous investigations.

Analyze the following security incident.

Provide:
1. Threat Summary
2. Root Cause
3. Severity Level
4. MITRE ATT&CK Mapping
5. Recommended Actions
6. Preventive Measures
7. Mention if issue appears recurring

-----------------------------------

Conversation History:
{state.get('conversation_history', '')}

-----------------------------------

User Question:
{state['user_question']}

-----------------------------------

Security Logs:
{state['log_result']}

-----------------------------------

Threat Detection Findings:
{state['threat_result']}

-----------------------------------

SOC Playbook Knowledge:
{state['rag_result']}
"""

    response = llm.invoke(prompt)

    return {
        "final_report": response.content
    }

# -----------------------------------
# Build Workflow
# -----------------------------------

workflow = StateGraph(AgentState)

workflow.add_node(
    "log_agent",
    log_agent
)

workflow.add_node(
    "threat_detection_agent",
    threat_detection_agent
)

workflow.add_node(
    "rag_agent",
    rag_agent
)

workflow.add_node(
    "rca_agent",
    rca_agent
)

# Entry Point
workflow.set_entry_point("log_agent")

# Workflow Connections
workflow.add_edge(
    "log_agent",
    "threat_detection_agent"
)

workflow.add_edge(
    "threat_detection_agent",
    "rag_agent"
)

workflow.add_edge(
    "rag_agent",
    "rca_agent"
)

workflow.add_edge(
    "rca_agent",
    END
)

# Compile Workflow
graph_app = workflow.compile()