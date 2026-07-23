install:
	uv init && \
	uv add python-dotenv && \
	uv add black && \
	uv add isort && \
	uv add langchain && \
	uv add langchain-openai && \
	uv add langchain-ollama

run:
	uv run python main.py

makeenv:
	ln -s '/Users/manish/Library/CloudStorage/Dropbox/python env file/dot.env' ./.env

clo:
	curl http://mmbp.local:11434

testlocal:
	uv run python testlocal.py

testlangsmith:
	uv run python langsmithTest.py

