# Deployment guide — Hugging Face Spaces

This repository includes a Docker setup for running the Streamlit app on Hugging Face Spaces.

## Before publishing

- Hugging Face account eligibility is subject to its Terms of Service and local age requirements. The current Hugging Face Terms state that an account holder must be at least 13; local laws may set a higher age or require guardian involvement.
- A public Space makes the running app accessible to people with its URL. Treat all input as untrusted and do not enter sensitive or confidential information.
- This app does not use an API key or external language model. It runs deterministic Python rules.

## Create the Space

1. Open [Hugging Face Spaces](https://huggingface.co/spaces) and sign in, subject to the eligibility note above.
2. Choose **Create new Space**.
3. Choose **Docker** as the Space SDK.
4. Give the Space a name such as `promptmind-ai`, and choose visibility deliberately. A public Space can be visited by anyone with its URL.
5. In the new Space repository, add the project files from this GitHub repository. The Space root must contain `Dockerfile`, `requirements.txt`, `app.py`, the `promptmind/` package, and a Space `README.md`.
6. Use the metadata from [README-HF.md](README-HF.md) as the Space repository's root `README.md`. Keep the main GitHub README in this repository unchanged.
7. Commit the files to the Space repository. Hugging Face builds the Docker image and starts the app on port `7860`.

## Files required in the Space repository

```text
Dockerfile
README.md          # use README-HF.md as the source
app.py
requirements.txt
promptmind/
  __init__.py
  engine.py
  providers.py
```

Tests and the GitHub Actions workflow are useful in the source repository but are not required to run the hosted app.

## Troubleshooting

- Check the Space **Build logs** if the image fails to build.
- Confirm the Space README metadata includes `sdk: docker` and `app_port: 7860`.
- Confirm the Dockerfile starts Streamlit on `0.0.0.0:7860`.
- After changing code in the Space repository, commit the changes to trigger a rebuild.

Official documentation: [Docker Spaces](https://huggingface.co/docs/hub/spaces-sdks-docker).
