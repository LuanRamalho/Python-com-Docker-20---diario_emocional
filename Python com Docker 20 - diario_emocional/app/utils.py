from textblob import TextBlob

def analisar_sentimento(texto):
    analise = TextBlob(texto)
    polaridade = analise.sentiment.polarity
    if polaridade > 0.2:
        return "Feliz"
    elif polaridade < -0.2:
        return "Triste"
    else:
        return "Neutro"

def mensagem_motivacional(emocao):
    mensagens = {
        "Feliz": "Continue espalhando sua alegria!",
        "Triste": "Dias difíceis acontecem. Você é mais forte do que imagina.",
        "Neutro": "Cada dia é uma nova chance para brilhar!",
    }
    return mensagens.get(emocao, "")
