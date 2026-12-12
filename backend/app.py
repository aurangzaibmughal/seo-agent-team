import gradio as gr
from app.main import app as fastapi_app

try:
    import spaces
    @spaces.GPU
    def init_gpu():
        return True
    init_gpu()
except Exception:
    pass

with gr.Blocks(title="SEO Agent Backend API") as demo:
    gr.Markdown("# 🚀 Autonomous Multi-Agent SEO Engine API")
    gr.Markdown(
        """
        Backend API is live and serving requests!
        - **Interactive API Documentation:** [/docs](/docs)
        - **Root Health Check:** [/](/)
        """
    )

app = gr.mount_gradio_app(fastapi_app, demo, path="/gradio")
