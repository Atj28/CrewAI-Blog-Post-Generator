# CrewAI Blog Post Generator

An AI-powered blog post generation system using CrewAI that extracts information from YouTube videos and creates comprehensive blog posts. This project uses a multi-agent approach with specialized agents for research and writing.

## Overview

This project leverages CrewAI's multi-agent framework to automate the process of:
1. **Researching** content from YouTube videos using a dedicated researcher agent
2. **Writing** high-quality blog posts based on the researched information using a writer agent

The system uses OpenAI's GPT-4 model and YouTube channel search tools to gather and process information.

## Features

- 🤖 **Multi-Agent System**: Two specialized AI agents working together
  - Blog Content Researcher: Extracts and compiles information from YouTube videos
  - Blog Writer: Transforms research into engaging blog posts
- 📺 **YouTube Integration**: Automatically searches and extracts content from YouTube channels
- 📝 **Automated Blog Generation**: Creates well-structured blog posts from video content
- 💾 **Memory & Caching**: Agents maintain memory and use caching for efficiency
- 🔄 **Sequential Processing**: Tasks execute in a logical sequence for optimal results

## Prerequisites

- Python 3.10 or higher
- OpenAI API key
- Access to the target YouTube channel

## Installation

1. **Clone the repository** (or navigate to the project directory):
   ```bash
   cd CrewAI
   ```

2. **Create a virtual environment** (if not already created):
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirement.txt
   ```

   Note: The requirements file is named `requirement.txt` (should ideally be `requirements.txt`)

## Configuration

1. **Create a `.env` file** in the project root:
   ```env
   OPENAI_API_KEY=your_openai_api_key_here
   ```

2. **Update the YouTube channel** in `tools.py`:
   - Modify the `youtube_channel_handle` parameter to point to your target YouTube channel
   - Currently configured for: `https://www.youtube.com/channel/UCNU_lfiiWBdtULKOw6X0Dig`

## Project Structure

```
CrewAI/
├── agents.py          # Agent definitions (researcher and writer)
├── crew.py            # Crew configuration and execution
├── tasks.py           # Task definitions for research and writing
├── tools.py           # YouTube channel search tool configuration
├── requirement.txt    # Python dependencies
├── new-blog-post.md   # Output file for generated blog posts
└── README.md          # This file
```

## Usage

1. **Activate your virtual environment**:
   ```bash
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

2. **Run the crew**:
   ```bash
   python crew.py
   ```

3. **Customize the topic**:
   - Edit `crew.py` and modify the `topic` parameter in the `crew.kickoff()` call
   - Example: `inputs={'topic':'AI VS ML VS DL vs Data Science'}`

4. **View the output**:
   - The generated blog post will be saved to `new-blog-post.md`

## How It Works

1. **Research Phase**: The `blog_researcher` agent:
   - Identifies relevant videos based on the topic
   - Extracts detailed information from YouTube channel videos
   - Compiles a comprehensive 3-paragraph report

2. **Writing Phase**: The `blog_writer` agent:
   - Takes the research report as input
   - Summarizes and structures the information
   - Creates a well-formatted blog post
   - Saves the output to `new-blog-post.md`

## Dependencies

- `crewai`: Multi-agent AI framework
- `crewai_tools`: Tools for CrewAI agents (YouTube search)
- `python-dotenv`: Environment variable management

## Configuration Options

### Agents (`agents.py`)
- **LLM Model**: Currently using `gpt-4-0125-preview`
- **Memory**: Enabled for both agents
- **Delegation**: Allowed for collaborative work

### Crew (`crew.py`)
- **Process**: Sequential execution
- **Memory**: Enabled
- **Caching**: Enabled for performance
- **Max RPM**: 100 requests per minute

## Customization

### Change the Topic
Edit the `inputs` parameter in `crew.py`:
```python
result=crew.kickoff(inputs={'topic':'Your Topic Here'})
```

### Change the YouTube Channel
Edit `tools.py`:
```python
yt_tool = YoutubeChannelSearchTool(
    youtube_channel_handle="your_channel_url_or_handle"
)
```

### Modify Agent Behavior
Edit `agents.py` to change:
- Agent goals and backstories
- Verbosity settings
- Memory configurations

## Output

The generated blog post is saved to `new-blog-post.md` in the project root directory.

## Troubleshooting

1. **Missing API Key**: Ensure `OPENAI_API_KEY` is set in your `.env` file
2. **Import Errors**: Make sure all dependencies are installed: `pip install -r requirement.txt`
3. **YouTube Channel Access**: Verify the YouTube channel URL is correct and accessible

## License

This project is open source and available for personal and educational use.

## Contributing

Feel free to submit issues, fork the repository, and create pull requests for any improvements.

## Notes

- The project uses sequential processing, meaning tasks execute one after another
- Both agents have access to the YouTube tool for flexibility
- The output file is automatically created/overwritten on each run

