import json
from pathlib import Path

from pydantic import JsonValue
import typst

TEMPLATES_DIR = Path(__file__).parent / "templates"

def render_typst(template_name: str, data: dict[str, JsonValue]) -> bytes:
    sys_inputs = {"exam": json.dumps(data)}
    return typst.compile(str(TEMPLATES_DIR / template_name),
                  sys_inputs=sys_inputs)
