from openai import OpenAI
from config import OPENROUTER_API_KEY, OPENROUTER_BASE_URL, MODEL
from loguru import logger
import json

client = OpenAI(api_key=OPENROUTER_API_KEY, base_url=OPENROUTER_BASE_URL)

def run_agent(system_prompt, user_message, tools=[], tool_registry={}):
    logger.info(f"Agent starting: {user_message[:60]}")
    
    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user",   "content": user_message}
    ]

    for step in range(10):  # max 10 rounds of thinking
        response = client.chat.completions.create(
            model=MODEL,
            messages=messages,
            tools=tools if tools else None
        )
        
        choice = response.choices[0]
        logger.info(f"Step {step+1}: {choice.finish_reason}")

        # AI is done thinking, return the answer
        if choice.finish_reason == "stop":
            return choice.message.content

        # AI wants to call a tool/function
        if choice.finish_reason == "tool_calls":
            messages.append(choice.message)
            for call in choice.message.tool_calls:
                fn_name = call.function.name
                args = json.loads(call.function.arguments)
                logger.info(f"Calling tool: {fn_name} with {args}")
                result = tool_registry[fn_name](**args)
                messages.append({
                    "role": "tool",
                    "tool_call_id": call.id,
                    "content": json.dumps(result)
                })

    return "Agent reached max steps"