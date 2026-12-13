import os
import json
import requests

from groq import Groq
import gradio as gr

# Initialize the Groq Client using your credentials
client = Groq(
    api_key=os.environ.get('GROQ_API_KEY')
)

# 1. Weather Tool function
def get_weather(location):
    api_key = os.environ.get("WEATHER_KEY")
    url = f"http://api.openweathermap.org/data/2.5/weather?q={location}&units=metric&appid={api_key}"
    try:
        response = requests.get(url)
        data = response.json()
        if data.get("cod") == 200:
            return json.dumps({
                "location": location,
                "temperature": data["main"]["temp"],
                "description": data["weather"][0]["description"]
            })
        else:
            return json.dumps({"error": "Could not fetch weather data for that city."})
    except Exception as e:
        return json.dumps({"error": str(e)})

# 2. Tool Definition for the LLM
tools = [{
    "type": "function",
    "function": {
        "name": "get_weather",
        "description": "Get current weather for a city",
        "parameters": {
            "type": "object",
            "properties": {
                "location": {
                    "type": "string",
                    "description": "The city name like mumbai, delhi, hyderabad"
                }
            },
            "required": ["location"]
        }
    }
}]

# 3. Agent Predict Loop
def respond_to_user(user_message):
    # Initialize/Reset context for each clean interaction
    llm_messages = [
        {
            "role": "system",
            "content": "You are a weather assistant. Use the get_weather function when asked about weather."
        },
        {
            "role": "user",
            "content": user_message
        }
    ]

    try:
        # First LLM Call to determine if a tool is needed
        response = client.chat.completions.create(
            messages=llm_messages,
            model="openai/gpt-oss-120b",
            tools=tools,
            tool_choice="auto"
        )
        
        response_message = response.choices[0].message

        # Check if the LLM wants to call a tool
        if response_message.tool_calls:
            tool_call = response_message.tool_calls[0]
            arguments = json.loads(tool_call.function.arguments)
            location = arguments.get('location')
            
            # Execute the local python function
            weather_results = get_weather(location)

            # Append model intent and the tool results to history
            llm_messages.append(response_message)
            llm_messages.append({
                "role": "tool",
                "tool_call_id": tool_call.id,
                "content": weather_results
            })

            # Second LLM Call with tool outputs
            final_response = client.chat.completions.create(
                messages=llm_messages,
                model="openai/gpt-oss-120b",
                tools=tools,
                tool_choice="auto"
            )
            return final_response.choices[0].message.content
        else:
            return response_message.content
            
    except Exception as e:
        return f"An error occurred: {str(e)}"

# 4. Create Gradio UI Interface
demo = gr.Interface(
    fn=respond_to_user,
    inputs=gr.Textbox(label="Ask me about the weather", placeholder="e.g., What is the weather in Mumbai right now?"),
    outputs=gr.Textbox(label="Assistant Response"),
    title="AI Weather Assistant 🌥️",
    description="Ask weather questions, and the agent will automatically query real-time data using OpenWeatherMap!"
)

# Run interface inside notebook
if __name__ == "__main__":
    demo.launch(
        server_name="0.0.0.0",
        server_port=int(os.environ.get("PORT", 7860))
    )
