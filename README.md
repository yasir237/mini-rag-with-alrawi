# mini-rag

This is a minimal implementation of the RAG model for question answering.

## Requirements

- Python 3.11 or later

#### Install Python using MiniConda

1) Download and install MiniConda from [here](https://docs.anaconda.com/free/miniconda/#quick-command-line-install)

2) Create a new environment using the following command:

```bash
conda create -n mini-rag-app python=3.11
```

3) Activate the environment:

```bash
conda activate mini-rag-app
```

### (Optional) Setup your command line interface for better readability

```bash
export PS1="\[\033[01;32m\]\u@\h:\w\n\[\033[00m\]\$ "
```

## Installation

### Install the required packages

```bash
pip install -r requirements.txt
```

### Setup the environment variables

Copy `.env.example` to `.env` and fill in your values:

```bash
cp .env.example .env
```

## Run the FastAPI server

```bash
uvicorn main:app --reload --host 0.0.0.0 --port 5000
```
