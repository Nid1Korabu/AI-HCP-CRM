from typing import TypedDict, Optional


class CRMState(TypedDict):
    user_input: str

    tool: Optional[str]

    current_data: Optional[dict]

    response: Optional[dict]