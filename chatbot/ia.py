from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB

# Base de treinamento
perguntas = [
    "como faço matrícula",
    "quais documentos matrícula",
    "consultar notas",
    "boletim escolar",
    "horário das aulas",
    "turnos escolares",
    "secretaria escola",
    "eventos escolares",
    "outros assuntos"
]

classes = [
    "matricula",
    "matricula",
    "notas",
    "notas",
    "horario",
    "horario",
    "secretaria",
    "eventos",
    "outros"
]

# IA
vectorizer = CountVectorizer()
X = vectorizer.fit_transform(perguntas)

model = MultinomialNB()
model.fit(X, classes)

# Respostas
respostas = {
    "matricula": "Para matrícula, são necessários RG, CPF, comprovante de residência e histórico escolar. O prazo deve ser consultado na secretaria.",

    "notas": "As notas e boletins podem ser consultados no portal do aluno. A média escolar segue os critérios definidos pela coordenação.",

    "horario": "As aulas acontecem nos turnos manhã e tarde. O calendário escolar está disponível na secretaria.",

    "secretaria": "A secretaria funciona de segunda a sexta, das 8h às 17h. Contato: (61) 0000-0000.",

    "eventos": "Os eventos escolares e reuniões de pais são divulgados pela coordenação.",

    "outros": "Você também pode tirar dúvidas sobre secretaria, eventos escolares, calendário, contato e atendimento aos responsáveis."
}

# Função principal
def responder(pergunta):
    pergunta = pergunta.lower()

    # Regras manuais
    if "matricula" in pergunta or "matrícula" in pergunta:
        return respostas["matricula"]

    if "nota" in pergunta or "boletim" in pergunta:
        return respostas["notas"]

    if "horario" in pergunta or "horário" in pergunta or "turno" in pergunta:
        return respostas["horario"]

    if "secretaria" in pergunta or "contato" in pergunta:
        return respostas["secretaria"]

    if "evento" in pergunta:
        return respostas["eventos"]

    if "outro" in pergunta:
        return respostas["outros"]

    # IA como apoio
    entrada = vectorizer.transform([pergunta])
    classe = model.predict(entrada)[0]

    return respostas[classe]