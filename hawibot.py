from modelo import treinar_modelo

modelo = treinar_modelo()

respostas = {
    "saudacao": "Olá! Como posso ajudar?",
    "agendamento": "Posso orientar sobre o agendamento de uma consulta.",
    "cancelamento_consulta": "Procure a recepção para cancelar sua consulta.",
    "cancelamento_exame": "Procure a recepção para cancelar seu exame.",
    "status_exame": "Solicite seus resultados à recepção autorizada.",
    "localizacao": "Clínica demonstrativa: Rua Exemplo, 2027.",
    "horario": "Atendemos de segunda a sexta, das 8h às 18h.",
    "fora_escopo": "Posso ajudar com informações sobre a clínica.",
    "status_consulta": "Consulte a recepção para verificar seu agendamento.",
}


def responder(mensagem, aguardando_agendamento=False):
    texto = mensagem.strip().lower().rstrip(".!?")

    if not texto:
        return "Digite sua mensagem.", aguardando_agendamento

    if texto in ("sair", "tchau", "até logo"):
        return "Até logo! Obrigado pelo contato.", False

    if texto in ("obrigado", "obrigada", "valeu", "não, obrigado"):
        return "Por nada! Estou à disposição.", aguardando_agendamento

    if texto in ("ok", "certo", "beleza", "blz"):
        return "Posso ajudar em algo mais?", aguardando_agendamento

    if aguardando_agendamento:
        if texto in ("manter", "manter sim", "desejo mantê-lo"):
            return "Nenhum cancelamento foi realizado pelo chatbot.", False

        if texto == "verificar":
            return "Consulte a recepção para confirmar seu agendamento.", False

        if texto == "voltar":
            return "Como posso ajudar?", False

        return "Digite manter, verificar ou voltar.", True

    if ("não" in texto or "nao" in texto) and "cancel" in texto:
        return "Deseja manter ou verificar seu agendamento?", True

    if texto in ("exame", "exames", "consulta", "consultas"):
        return "Deseja agendar, cancelar ou consultar informações?", False

    intencao = modelo.predict([mensagem])[0]
    confianca = max(modelo.predict_proba([mensagem])[0])

    if confianca < 0.40:
        return "Pode explicar melhor sua solicitação?", False

    return respostas[intencao], False


if __name__ == "__main__":
    print("Bem-vindo ao HawiBot!")

    estado = False

    while True:
        mensagem = input("Você: ")
        resposta, estado = responder(mensagem, estado)

        print("HawiBot:", resposta)

        if mensagem.strip().lower().rstrip(".!?") in ("sair", "tchau", "até logo"):
            break
