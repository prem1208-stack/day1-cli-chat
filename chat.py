import os
from dotenv import load_dotenv
from anthropic import Anthropic

load_dotenv()
client = Anthropic()

MODEL = os.getenv("ANTHROPIC_MODEL", "claude-sonnet-4-6")

# Sonnet 4.6 pricing per million tokens (as of May 2026)
INPUT_COST_PER_MTOK = 3.0    # $3 per million input tokens
OUTPUT_COST_PER_MTOK = 15.0  # $15 per million output tokens

SYSTEM_PROMPT = """You are a sharp commercial strategy advisor with deep experience in food delivery, q-commerce, and ads monetization across emerging markets. Be concrete, push back when the user is being vague, and prefer examples over abstractions."""

def chat():
    conversation = []
    total_input_tokens = 0
    total_output_tokens = 0
    
    print("Chat started. Type 'exit' to quit, 'reset' to clear history, 'cost' to see usage.\n")
    
    while True:
        user_input = input("You: ").strip()
        
        if user_input.lower() == "exit":
            print(f"\nFinal usage: {total_input_tokens} input + {total_output_tokens} output tokens")
            cost = (total_input_tokens / 1_000_000) * INPUT_COST_PER_MTOK + \
                   (total_output_tokens / 1_000_000) * OUTPUT_COST_PER_MTOK
            print(f"Total cost: ${cost:.4f}")
            break
        if user_input.lower() == "reset":
            conversation = []
            print("[History cleared]\n")
            continue
        if user_input.lower() == "cost":
            cost = (total_input_tokens / 1_000_000) * INPUT_COST_PER_MTOK + \
                   (total_output_tokens / 1_000_000) * OUTPUT_COST_PER_MTOK
            print(f"[Running total: {total_input_tokens} in + {total_output_tokens} out = ${cost:.4f}]\n")
            continue
        if not user_input:
            continue
        
        conversation.append({"role": "user", "content": user_input})
        
        print("Claude: ", end="", flush=True)
        assistant_text = ""
        
        with client.messages.stream(
            model=MODEL,
            max_tokens=1024,
            system=SYSTEM_PROMPT,
            messages=conversation,
        ) as stream:
            for text in stream.text_stream:
                print(text, end="", flush=True)
                assistant_text += text
            
            # Get usage info after stream completes
            final_message = stream.get_final_message()
            input_tokens = final_message.usage.input_tokens
            output_tokens = final_message.usage.output_tokens
            
            total_input_tokens += input_tokens
            total_output_tokens += output_tokens
        
        # Per-turn cost
        turn_cost = (input_tokens / 1_000_000) * INPUT_COST_PER_MTOK + \
                    (output_tokens / 1_000_000) * OUTPUT_COST_PER_MTOK
        
        print(f"\n[This turn: {input_tokens} in + {output_tokens} out = ${turn_cost:.4f}]\n")
        
        conversation.append({"role": "assistant", "content": assistant_text})

if __name__ == "__main__":
    chat()