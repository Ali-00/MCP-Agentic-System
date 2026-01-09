from pydantic import BaseModel
from typing import Dict, Any
from datetime import datetime
import uuid

class MCPMessage(BaseModel):
    id: str
    type: str 
    source: str
    timestamp: str
    context: Dict[str, Any]
    payload: Dict[str, Any]

def create_mcp_message(
    msg_type: str,
    source: str,
    context: Dict[str, Any],
    payload: Dict[str, Any]
) -> MCPMessage:
    return MCPMessage(
        id=str(uuid.uuid4()),
        type=msg_type,
        source=source,
        timestamp=datetime.utcnow().isoformat(),
        context=context,
        payload=payload
    )
