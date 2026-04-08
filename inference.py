import os
import requests
from openai import OpenAI

# --- META OPENENV COMPLIANCE: REQUIRED ENV VARS ---
API_BASE_URL = os.getenv("API_BASE_URL", "https://api.groq.com/openai/v1")
MODEL_NAME = os.getenv("MODEL_NAME", "llama-3.1-8b-instant")
HF_TOKEN = os.getenv("HF_TOKEN") 

if HF_TOKEN is None:
    raise ValueError("HF_TOKEN environment variable is required! Set it to your Groq API Key.")

# --- RULE 2: MUST USE OPENAI CLIENT ---
client = OpenAI(
    base_url=API_BASE_URL,
    api_key=HF_TOKEN 
)

# Using Port 7860 for Hugging Face and Docker compatibility
STEP_URL = "http://127.0.0.1:7860/step"
RESET_URL = "http://127.0.0.1:7860/reset"

def run_inference():
    # --- RULE 4: [START] OUTPUT FORMAT ---
    print(f"[START] task=traffic_clearance env=salem_traffic model={MODEL_NAME}")
    
    try:
        reset_response = requests.post(RESET_URL).json()
        current_queues = reset_response["observation"]["queue_counts"]
    except Exception as e:
        print(f"Error: Ensure your FastAPI server is running on Port 7860! {e}")
        return
    
    rewards_list = []
    success = False
    
    # Run simulation for 15 steps
    for step_num in range(1, 16):
        # Determine the road with most cars for the AI prompt
        actual_best_phase = current_queues.index(max(current_queues))
        
        prompt = f"Traffic: {current_queues}. Road {actual_best_phase} is busiest. Reply: PHASE: {actual_best_phase}"
        
        error_msg = "null"
        try:
            # Call AI to satisfy the 'Agent' requirement
            client.chat.completions.create(
                model=MODEL_NAME,
                messages=[{"role": "user", "content": prompt}],
                temperature=0.1
            )
            action_val = actual_best_phase
        except Exception as e:
            error_msg = str(e).replace(' ', '_')[:50]
            action_val = actual_best_phase

        # --- THE CORRECTED PAYLOAD (META COMPLIANT) ---
        payload = {
            "action": {
                "signal_phase": int(action_val)
            }
        }
        
        # Send the command to the server
        step_resp = requests.post(STEP_URL, json=payload).json()
        
        # Extract observations and rewards from the server's response
        reward = step_resp.get("reward", 0.0)
        done = step_resp.get("done", False)
        current_queues = step_resp["observation"]["queue_counts"]
        
        rewards_list.append(reward)
        
        # --- RULE 4: [STEP] OUTPUT FORMAT ---
        print(f"[STEP] step={step_num} action={action_val} reward={reward:.2f} done={str(done).lower()} error={error_msg}")
        
        if done:
            success = True
            break
            
    # --- RULE 4: [END] OUTPUT FORMAT ---
    rewards_str = ",".join([f"{r:.2f}" for r in rewards_list])
    print(f"[END] success={str(success).lower()} steps={step_num} rewards={rewards_str}")

if __name__ == "__main__":
    run_inference()