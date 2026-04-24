import gradio as gr
import os

# Lista arquivos da pasta atual (ignora pastas)
def listar_arquivos():
    arquivos = [
        f for f in os.listdir(".")
        if os.path.isfile(f)
    ]
    return arquivos

# Retorna o arquivo selecionado para download
def baixar_arquivo(nome_arquivo):
    if nome_arquivo and os.path.exists(nome_arquivo):
        return nome_arquivo
    return None

with gr.Blocks() as app:
    gr.Markdown("## 📂 Downloader de arquivos locais")

    dropdown = gr.Dropdown(
        choices=listar_arquivos(),
        label="Selecione um arquivo"
    )

    btn_refresh = gr.Button("🔄 Atualizar lista")

    download = gr.File(label="Baixar arquivo")

    def atualizar_lista():
        return gr.Dropdown.update(choices=listar_arquivos())

    btn_refresh.click(atualizar_lista, outputs=dropdown)

    dropdown.change(baixar_arquivo, inputs=dropdown, outputs=download)

app.launch(share=True)
