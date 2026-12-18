from modelo import treinar_modelo

modelo = treinar_modelo()

testes = [
    ("Tem algum médico disponível para me atender?", "agendamento"),
    ("Quero reservar uma consulta para amanhã", "agendamento"),
    ("Preciso retirar minha consulta da agenda", "cancelamento_consulta"),
    ("Quero desmarcar a visita ao médico", "cancelamento_consulta"),
    ("Pode desmarcar meu exame de sangue?", "cancelamento_exame"),
    ("Preciso cancelar o exame de amanhã", "cancelamento_exame"),
    ("Como posso baixar meu laudo?", "status_exame"),
    ("O resultado do meu exame já saiu?", "status_exame"),
    ("Pode me passar a localização?", "localizacao"),
    ("Em que rua fica a unidade?", "localizacao"),
    ("Vocês funcionam durante a semana?", "horario"),
    ("A que horas a recepção fecha?", "horario"),
    ("Olá, como vai você?", "saudacao"),
    ("Oi, tudo certo?", "saudacao"),
    ("Qual é a receita de um bolo?", "fora_escopo"),
    ("Quem ganhou a Copa do Mundo?", "fora_escopo"),
    ("Qual a data do retorno que agendei?", "status_consulta"),
    ("Meu atendimento já está confirmado?", "status_consulta"),
]

acertos = 0
aceitas = 0
acertos_aceitos = 0

for mensagem, esperado in testes:
    previsao = modelo.predict([mensagem])[0]
    confianca = max(modelo.predict_proba([mensagem])[0])

    if previsao == esperado:
        acertos += 1

    if confianca >= 0.40:
        aceitas += 1

        if previsao == esperado:
            acertos_aceitos += 1

    print(f"Mensagem: {mensagem}")
    print(f"Esperado: {esperado}")
    print(f"Previsão: {previsao} | Confiança: {confianca:.1%}")
    print()

print(f"Acurácia geral: {acertos / len(testes):.1%}")
print(f"Cobertura: {aceitas / len(testes):.1%}")

if aceitas > 0:
    print(f"Acurácia das classificações aceitas: {acertos_aceitos / aceitas:.1%}")
