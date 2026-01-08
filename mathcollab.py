import json
from typing import TypedDict, List, Dict, Any

################################ Sem ultilizar LLM ###############################################################

# Eestado compartilhado
class SimpleAgentState(TypedDict):
    original_query: str
    plan: List[Dict[str, str]] | None
    current_task_idx: int
    intermediate_results: Dict[str, str]
    final_response: str | None
    error: str| None
    current_task_description: str| None
    current_specialist_type: str | None
    current_task_id: str | None
    specialist_id: str | None

# Planejador Simples divide em calculo e explicaçao
def planner_noded(state: SimpleAgentState) -> Dict[str, Any]:
    query = state["original_query"]
    plan = [
        {
            "task_id": "do_math",
            "specialist_type": "mathematician",
            "description": f"Resolva a seguinte expressao matematica: {query}"
        },
        {
            "task_id": "explain_result",
            "specialist_type": "writer",
            "description": f"Explique nna linguagem simples o resultado do calculo feito na tarefa 'do_math'. "
        }

    ]
    return {
        "plan": plan,
        "current_task_idx": 0,
        "intermediate_results": {},
        "error": None,
        "specialist_type": None
    }

def prepare_next_task_node(state: SimpleAgentState) -> Dict[str, Any]:
    plan = state.get("plan", [])
    current_task_idx = state.get("current_task_idx", 0)
    if not plan or current_task_idx >= len(plan):
        return {"current_task_id": None,
                "current_task_description": None,
                "current_specialist_type": None }
    current_task = plan[current_task_idx]
    return {
        "current_task_id": current_task["task_id"],
        "current_task_deescription": current_task["description"],
        "current_specialist_type": current_task["specialist_type"]
    }

def mathematician_node(state: SimpleAgentState) -> Dict[str, str]:
    desc = state.get("current_task_description", "")
    import re
    match = re.search(r":\s*(.+)", desc)
    if not match:
        return {"specialist_result": "Nao foi possivel ncontrar uma expressao matematica"}
    expr = match.group(1).strip()
    try:
        result = eval(expr)
        return {"specialist_result": str(result)}
    except Exception as e:
        return {"specialist_result":f"erro ao calcular: {e}"}