# 🌤️ AI Weather Assistant | AgentClimate

An AI-powered weather assistant that provides real-time weather information using natural language queries.

This project integrates **Groq LLM, OpenWeatherMap API, Python, and Gradio** to create an intelligent weather assistant capable of understanding user questions and retrieving live weather data through AI function calling.

Visit: [AgentClimate](https://agentclimate-3.onrender.com/)
## 🚀 Features

- 🌍 Get real-time weather information for cities worldwide
- 🤖 AI-powered conversational weather assistant
- 🌡️ Retrieve current temperature and weather conditions
- 🧠 Intelligent function calling using Groq LLM
- 💬 Interactive user interface built with Gradio
- ☁️ Cloud deployment using Render
- 🔐 Secure API key management using environment variables

## 🛠️ Tech Stack

| Technology | Purpose |
|------------|---------|
| Python | Backend development |
| Gradio | Web user interface |
| Groq API | LLM inference |
| GPT-OSS-120B | Large Language Model |
| OpenWeatherMap API | Real-time weather data |
| Requests | HTTP API communication |
| GitHub | Version control |
| Render | Cloud hosting |

## 🏗️ Application Architecture

The application uses an AI agent workflow with LLM function calling.

### Workflow

1. The user enters a weather-related question.
2. Gradio forwards the question to the Python backend.
3. The Groq LLM analyzes the user's request.
4. The LLM determines whether the weather tool is required.
5. The `get_weather()` function retrieves weather data from OpenWeatherMap.
6. The retrieved data is returned to the LLM.
7. The LLM generates a natural language response.
8. Gradio displays the final response.

### Example Interaction

**User:**
> What is the weather in Hyderabad right now?

**AI Assistant:**
> The current temperature in Hyderabad is 28°C with clear skies.

*Note: The above response is illustrative. Actual weather information is retrieved dynamically.*

## 📂 Project Structure

```text
AgentClimate/
│
├── app.py
├── requirement.txt
└── README.md
```

### File Descriptions

- **app.py**: Main application containing the AI agent, weather tool, Groq integration, and Gradio interface.
- **requirement.txt**: Python dependencies required to run the application.
- **README.md**: Project documentation.

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/pranay-sankar-muppanenei/AgentClimate.git
```

Navigate to the project directory:

```bash
cd AgentClimate
```

### 2. Install Dependencies

```bash
pip install -r requirement.txt
```

### 3. Configure API Keys

The application requires two API keys:

- **GROQ_API_KEY**: API key for Groq LLM
- **WEATHER_KEY**: API key for OpenWeatherMap

Set these environment variables before running the application.

Example for Linux/macOS:

```bash
export GROQ_API_KEY="your_groq_api_key"
export WEATHER_KEY="your_openweather_api_key"
```

Example for Windows PowerShell:

```powershell
$env:GROQ_API_KEY="your_groq_api_key"
$env:WEATHER_KEY="your_openweather_api_key"
```

### 4. Run the Application

```bash
python app.py
```

Open the local URL displayed in the terminal.

## 🧠 AI Agent and Function Calling

The application uses the **GPT-OSS-120B** model through Groq.

The LLM identifies when external weather information is needed and invokes a predefined Python function.

```python
get_weather(location)
```

This function communicates with the OpenWeatherMap API to retrieve:

- 🌡️ Current temperature
- ☁️ Weather description
- 📍 City information

The weather data is returned to the LLM, which generates a conversational response.

### Concepts Demonstrated

- Large Language Models (LLMs)
- AI Agents
- Function Calling
- Tool Integration
- REST API Integration
- Prompt Engineering
- Cloud Deployment

## ☁️ Deployment on Render

The application can be deployed using Render Web Services.

### Build Command

```bash
pip install -r requirement.txt
```

### Start Command

```bash
python app.py
```

### Environment Variables

Configure the following variables in Render:

```text
GROQ_API_KEY
WEATHER_KEY
```

The Gradio application listens on the port provided by Render.

## 💬 Example Questions

Users can ask:

- 🌤️ What is the weather in Hyderabad?
- 🌡️ What's the current temperature in Mumbai?
- ☁️ How is the weather in Delhi right now?
- 🌍 Tell me the weather conditions in London.
- ☀️ Is it hot in Chennai today?

## 🔮 Future Enhancements

- 📍 Automatic location detection
- 📅 Multi-day weather forecasting
- 🌧️ Weather alerts and rainfall predictions
- 📊 Interactive weather dashboards
- 🗣️ Voice-based weather queries
- 🌎 Multilingual weather assistance
- 💬 Conversation memory

## 👨‍💻 Author

**Pranay Sankar Muppaneni**

GitHub: [pranay-sankar-muppanenei](https://github.com/pranay-sankar-muppanenei)

## 📜 License

No license has been specified for this project.

---

⭐eful, consider starring the repository!
