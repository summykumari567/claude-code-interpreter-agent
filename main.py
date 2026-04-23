import anthropic
import json
from tools import run_python, read_file, write_file

client = anthropic.Anthropic()

TOOLS = [
    {
        "name": "run_python",
        "description": "Execute Python code",
        "input_schema": {
            "type": "object",
            "properties": {
                "code": {"type": "string"}
            },
            "required": ["code"]
        }
    },
    {
        "name": "read_file",
        "description": "Read file content",
        "input_schema": {
            "type": "object",
            "properties": {
                "path": {"type": "string"}
            },
            "required": ["path"]
        }
    },
    {
        "name": "write_file",
        "description": "Write content to file",
        "input_schema": {
            "type": "object",
            "properties": {
                "path": {"type": "string"},
                "content": {"type": "string"}
            },
            "required": ["path", "content"]
        }
    }
]


def agent_loop(task: str):
    messages = [{"role": "user", "content": task}]

    while True:
        response = client.messages.create(
            model="claude-sonnet-4-5",
            max_tokens=500,
            tools=TOOLS,
            messages=messages
        )

        msg = response.content[0]

        if msg.type == "tool_use":
            tool_name = msg.name
            tool_input = msg.input

            if tool_name == "run_python":
                result = run_python(tool_input["code"])
            elif tool_name == "read_file":
                result = read_file(tool_input["path"])
            elif tool_name == "write_file":
                result = write_file(tool_input["path"], tool_input["content"])
            else:
                result = "Unknown tool"

            messages.append({
                "role": "assistant",
                "content": msg
            })

            messages.append({
                "role": "user",
                "content": [{
                    "type": "tool_result",
                    "tool_use_id": msg.id,
                    "content": result
                }]
            })

        else:
            print("Final Answer:", msg.text)
            break


if __name__ == "__main__":
    task = input("Enter task: ")
    agent_loop(task)