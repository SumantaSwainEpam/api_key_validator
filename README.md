# API Key Validator

A collection of Python utilities for validating API keys across different AI services (OpenAI, Google Gemini) and any custom API endpoint.

**Author:** Sumanta Swain

---

## 📋 Overview

This project provides three validation tools:
1. **Generic API Key Validator** - Works with any API service
2. **OpenAI API Key Validator** - Specialized for OpenAI APIs
3. **Gemini API Key Validator** - Specialized for Google Gemini APIs

---

## 📁 Project Structure

```
API_KEY_Validator/
├── validate_api_key.py       # Generic validator (any API)
├── check_openai_api_key.py   # OpenAI specific validator
├── check_gemini_api_key.py   # Gemini specific validator
├── .env                       # API keys storage (not in repo)
├── pyproject.toml            # Project metadata
└── README.md                 # This file
```

---

## 🚀 Quick Start

### Prerequisites

```bash
pip install requests python-dotenv openai google-generativeai
```

### Setup

1. **Create a `.env` file** in this directory:
```env
OPENAI_API_KEY=sk-your-openai-key-here
GEMINI_API_KEY=your-gemini-key-here
```

2. **Never commit the `.env` file** to version control!

---

## 🔧 Tools

### 1. validate_api_key.py - Universal API Validator ⭐

A flexible, generic script that can validate **any API key** by making test requests to user-specified endpoints.

#### Features
- ✅ Works with any REST API
- ✅ Customizable HTTP methods (GET, POST, PUT, DELETE, etc.)
- ✅ Customizable header names
- ✅ Clear success/failure feedback
- ✅ Comprehensive error handling
- ✅ No service-specific dependencies

#### Usage

```bash
python validate_api_key.py <endpoint_url> <api_key> [header_name] [method]
```

#### Parameters

| Parameter | Required | Default | Description |
|-----------|----------|---------|-------------|
| `endpoint_url` | ✅ Yes | - | The API endpoint to test |
| `api_key` | ✅ Yes | - | The API key to validate |
| `header_name` | ❌ No | `Authorization` | Header name for the API key |
| `method` | ❌ No | `GET` | HTTP method to use |

#### Examples

**Example 1: OpenAI API with default Authorization header**
```bash
python validate_api_key.py https://api.openai.com/v1/models "Bearer sk-proj-1234567890"
```

**Example 2: Custom header name (X-API-Key)**
```bash
python validate_api_key.py https://api.example.com/validate "api-key-12345" "X-API-Key"
```

**Example 3: Using POST method**
```bash
python validate_api_key.py https://api.service.com/auth "token123" "Authorization" "POST"
```

**Example 4: Gemini API**
```bash
python validate_api_key.py https://generativelanguage.googleapis.com/v1/models "AIzaSy..." "x-goog-api-key"
```

#### Response Codes

| Code | Meaning |
|------|---------|
| ✅ 200 | API key is valid and working |
| ❌ 401 | Unauthorized - Invalid API key |
| ❌ 403 | Forbidden - Lacks permissions |
| ❌ 404 | Endpoint not found |
| ⚠️ Other | Check API documentation |

---

### 2. check_openai_api_key.py - OpenAI Validator

Validates OpenAI API keys by testing against the OpenAI API with proper error handling.

#### Features
- ✅ Reads API key from `.env` file
- ✅ Lists available models to verify key
- ✅ Detailed error messages (Authentication, Rate Limit, Network, etc.)
- ✅ Test agent functionality

#### Usage

```bash
python check_openai_api_key.py
```

#### What it does
1. Loads `OPENAI_API_KEY` from `.env` file
2. Initializes OpenAI client
3. Attempts to list available models
4. Runs a test agent query
5. Reports success or specific error

#### Expected Output

**Success:**
```
✅ OpenAI API key is valid!
Available models count: 50+

Testing agent...
Agent response: The capital of France is Paris.
```

**Failure:**
```
❌ Invalid OpenAI API key. Please check your key and try again.
```

#### Error Types Handled
- `AuthenticationError` - Invalid API key
- `APIConnectionError` - Network issues
- `RateLimitError` - Rate limit exceeded
- `APIError` - General API errors
- General exceptions

---

### 3. check_gemini_api_key.py - Gemini Validator

Validates Google Gemini API keys by testing against the Gemini API.

#### Features
- ✅ Reads API key from `.env` file
- ✅ Lists available Gemini models
- ✅ Test agent functionality with Gemini 2.0 Flash
- ✅ Comprehensive error handling

#### Usage

**Basic validation:**
```bash
python check_gemini_api_key.py
```

**Test agent mode:**
```bash
python check_gemini_api_key.py test
```

#### What it does
1. Loads `GEMINI_API_KEY` from `.env` file
2. Configures Gemini AI client
3. Lists available models (lightweight check)
4. Tests agent with a sample query
5. Reports success or error

#### Expected Output

**Success:**
```
✅ Gemini API key is valid!
Available models count: 15

Testing Gemini agent...
Agent response: The capital of France is Paris.
```

**Failure:**
```
❌ Invalid Gemini API key or error: [error details]
```

---

## 📝 Environment Variables

Create a `.env` file in this directory:

```env
# OpenAI API Key
OPENAI_API_KEY=sk-proj-your-key-here

# Google Gemini API Key
GEMINI_API_KEY=AIzaSy-your-key-here
```

### Getting API Keys

**OpenAI:**
1. Visit https://platform.openai.com/api-keys
2. Sign up/Login
3. Create new API key
4. Copy and paste into `.env` file

**Google Gemini:**
1. Visit https://makersuite.google.com/app/apikey
2. Sign in with Google account
3. Create API key
4. Copy and paste into `.env` file

---

## 🛠️ Installation

### Option 1: Using pip (Recommended)

```bash
pip install requests python-dotenv openai google-generativeai
```

### Option 2: Using uv (Modern Python Package Manager)

```bash
uv pip install requests python-dotenv openai google-generativeai
```

---

## 💡 Usage Examples

### Scenario 1: Quick API Key Check

Before starting a project, validate your API keys:

```bash
# Check OpenAI
python check_openai_api_key.py

# Check Gemini
python check_gemini_api_key.py
```

### Scenario 2: Validate Any API

Testing a new API service:

```bash
python validate_api_key.py https://api.newservice.com/v1/test "your-api-key" "X-API-Key"
```

### Scenario 3: Debugging API Issues

When your API calls fail in production:

```bash
# Verify the key is still valid
python validate_api_key.py <your-endpoint> <your-key>
```

---

## 🔒 Security Best Practices

1. **Never commit `.env` files** to version control
2. **Add `.env` to `.gitignore`**
3. **Use environment variables** in production
4. **Rotate API keys regularly**
5. **Use separate keys** for development and production
6. **Set up billing alerts** on API provider dashboards
7. **Review API key permissions** and scopes

---

## 🐛 Troubleshooting

### Common Issues

**Issue: "Module not found"**
```bash
# Solution: Install dependencies
pip install requests python-dotenv openai google-generativeai
```

**Issue: "API key not found"**
```bash
# Solution: Ensure .env file exists and has correct format
cat .env  # Check file contents
```

**Issue: "401 Unauthorized"**
- Verify API key is correct
- Check if key has expired
- Ensure proper header format (e.g., "Bearer" prefix for OpenAI)

**Issue: "Rate limit exceeded"**
- Wait and retry later
- Check your API plan limits
- Implement rate limiting in your code

---

## 📊 Testing

Run all validators:

```bash
# Test OpenAI
python check_openai_api_key.py

# Test Gemini
python check_gemini_api_key.py

# Test generic validator with OpenAI
python validate_api_key.py https://api.openai.com/v1/models "Bearer YOUR_KEY"
```

---

## 🤝 Contributing

Contributions are welcome! Ideas for improvements:
- Add validators for other AI services (Anthropic, Cohere, etc.)
- Add async/await support
- Create CLI with better UX
- Add logging capabilities
- Add batch validation

---

## 📄 License

This project is part of a personal learning collection. Feel free to use and modify.

---

## 🆘 Support & Contact

**Author:** Sumanta Swain

For issues or questions:
1. Check the troubleshooting section above
2. Verify API keys are correctly formatted
3. Ensure all dependencies are installed
4. Check Python version compatibility (Python 3.8+)

---

## 🔗 Related Projects

This is part of a larger Python AI project collection:
- **AI_Agent** - Task automation using Gemini AI
- **Gemini_Gen_AI** - Streamlit chatbot
- **generateText** - AI-powered code generation
- **Travel_Planner_Agent** - Multi-agent travel system

---

**Built with ❤️ by Sumanta Swain**
