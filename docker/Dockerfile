# GPU environment for run_reader.py: vLLM 0.12.0 with PyTorch 2.9.0 and CUDA 12.9, pinned by digest, plus requirements.txt.
FROM vllm/vllm-openai:v0.12.0@sha256:6766ce0c459e24b76f3e9ba14ffc0442131ef4248c904efdcbf0d89e38be01fe
WORKDIR /workspace
COPY requirements.txt /tmp/requirements.txt
RUN ln -s /usr/bin/python3 /usr/local/bin/python && python -m pip install --no-cache-dir -r /tmp/requirements.txt
ENV PYTHONPATH=/workspace PYTHONDONTWRITEBYTECODE=1
ENTRYPOINT []
CMD ["bash"]
