import csv
from pathlib import Path
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline


def treinar_modelo():
    caminho = Path(__file__).with_name("dataset.csv")

    with caminho.open(encoding="utf-8-sig") as arquivo:
        dados = list(csv.DictReader(arquivo))

    mensagens = [linha["mensagem"] for linha in dados]
    intencoes = [linha["intencao"] for linha in dados]

    modelo = make_pipeline(
        TfidfVectorizer(strip_accents="unicode", ngram_range=(1, 2)),
        LogisticRegression(alpha=0.2, max_iter=1000),
    )

    modelo.fit(mensagens, intencoes)

    return modelo


if __name__ == "__main__":
    modelo = treinar_modelo()

    print("Modelo treinado com sucesso!")

    while True:
        mensagem = input("Digite uma mensagem: ")

        if mensagem.lower().strip() == "sair":
            break

        intencao = modelo.predict([mensagem])[0]

        probabilidades = modelo.predict_proba([mensagem])[0]

        confianca = max(probabilidades)

        if confianca < 0.40:
            print("Não compreendi sua solicitação. Pode explicar melhor?")
        else:
            print("Intenção identificada:", intencao)

        print(f"Confiança estimada: {confianca:.1%}")
