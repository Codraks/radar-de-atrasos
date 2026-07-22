"""
Baixa os arquivos da base VRA (Voo Regular Ativo) da ANAC.

Implementação prevista para a Fase 1, após confirmarmos juntos a URL
atual do portal de dados abertos da ANAC e o período a baixar.
"""


def download_vra_files(output_dir: str) -> None:
    raise NotImplementedError("Implementação prevista para a Fase 1")


if __name__ == "__main__":
    download_vra_files("data/raw")
