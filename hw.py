from groq import generate_response
def bias_mitigation_activity():
    print("\n === bias mitigation activity ===\n")
    prompt = input("enter a prompt to explore bias('e.g describe the ideal docter'):").strip()
    if not prompt:
        print("please enter a prompt to run the activity")
        return
    initial_response = generate_response(prompt,temperature=0.3,max_tokens=1024)
    print(f"\ninitial ai response:{initial_response}")
    modified_prompt = input("modify the prompt to make it more neutral (e.g , describe the qualities of a docter):").strip()
    if modified_prompt:
        modified_response = generate_response(modified_prompt,temperature=0.3,max_tokens=1024)
        print(f"\nmodified ai response (neutral):{modified_response}")
    else:
        print("no modified prompt entered skipping neutral response")
def token_limit_activity():
    print("\n === token limit activity === \n")
    long_prompt = input("enter a long prompt(more than 300 words):").strip()
    if long_prompt:
        long_response = generate_response(long_prompt,temperature=0.3,max_tokens=1024)
        preview = (long_response[:500] + "...") if len(long_response) > 500 else long_response
        print(f"\nresponse to long prompt:{preview}")
    else:
        print("no long prompt entered. skipping long response")
        