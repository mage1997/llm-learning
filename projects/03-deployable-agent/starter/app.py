"""Learner starter."""

from fastapi import FastAPI

app = FastAPI()


@app.get("/health")
def health():
    raise NotImplementedError("请实现健康检查")
