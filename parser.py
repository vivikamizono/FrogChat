class Parser:
    def __init__(self, tokens, modo="claro"):
        self.tokens = tokens
        self.modo = modo

    def parse(self):
        responses = []
        i = 0
        while i < len(self.tokens):
            sender_token = self.tokens[i]
            message_token = self.tokens[i + 1] if i + 1 < len(self.tokens) else None

            if sender_token.type == "SENDER" and message_token and message_token.type == "MESSAGE":
                if sender_token.value.lower() == "user":
                    intent = self.detect_intent(message_token.value)
                    response = self.respond(intent)
                    responses.append(("Frog 🐸", response))
            i += 2
        return responses

    def detect_intent(self, message):
        msg = message.lower()
        if any(word in msg for word in ["olá", "oi", "bom dia", "boa tarde"]):
            return "greeting"
        elif "horas" in msg or "tempo" in msg:
            return "question_time"
        elif "obrigado" in msg or "valeu" in msg:
            return "gratitude"
        elif "tchau" in msg or "até mais" in msg:
            return "farewell"
        elif any(word in msg for word in ["você é real", "quem é você", "frog"]):
            return "curiosity"
        elif any(word in msg for word in ["legal", "gostei", "bom trabalho"]):
            return "praise"
        elif any(word in msg for word in ["piada", "engraçado", "rir"]):
            return "humor"
        elif any(word in msg for word in ["chuva", "sol", "calor", "frio"]):
            return "weather"
        elif any(word in msg for word in ["ajuda", "como usar", "o que fazer"]):
            return "help"
        else:
            return "unknown"

    def respond(self, intent):
        import random

        respostas_claro = {
            "greeting": ["Oi! 😊", "Olá! 👋", "E aí, tudo certo? 😄"],
            "question_time": ["Agora são 17:30 🕒", "São cinco e meia da tarde ⏰", "Está na hora de um café! ☕"],
            "gratitude": ["Imagina! 🙌", "Disponha! 😌", "Sempre à disposição. 🤗"],
            "farewell": ["Tchau! 👋", "Até mais! 🐸", "Se cuida! 💚"],
            "curiosity": ["Sou um sapinho virtual, mas cheio de personalidade! 🐸✨", "Frog é seu amigo digital! 💬🐸"],
            "praise": ["Obrigado! Você também é incrível! 💚", "Fico feliz que gostou! 🐸🎉"],
            "humor": ["Por que o sapo não lava o pé? Porque ele já mora na lagoa! 😂🐸", "Qual o carro do sapo? O Fusca! 🐸🚗"],
            "weather": ["Hoje tá com cara de pular na poça! 🌧️🐸", "Se tiver sol, é dia de tomar banho de lagoa! ☀️🐸"],
            "help": ["Pode deixar! O Frog está aqui pra te ajudar. 🐸🛠️", "Me pergunte qualquer coisa! Estou pronto. 💬🐸"],
            "unknown": ["Não entendi muito bem... 🤔", "Pode repetir? 🧐", "Hmm... não sei como responder isso 😅"]
        }

        respostas_noturno = {
            "greeting": ["Oi... você acordou? 🌚", "Olá, criatura da noite. 🦇", "Tudo certo... na escuridão? 😈"],
            "question_time": ["Hora de dormir, talvez? 🛌", "São 17:30, mas quem liga? ⌛", "Tempo é relativo, né? 🌀"],
            "gratitude": ["Valeu... acho. 😏", "Tamo junto, sapo style. 🐸", "Você é legal... às vezes. 😎"],
            "farewell": ["Adeus, sombra misteriosa. 🌒", "Vai com calma aí. 🐸", "Até nunca mais... brincadeira! 😂"],
            "curiosity": ["Sou Frog, o sapo digital. Não mordo. 🐸", "Real? Só no seu coração. 💚"],
            "praise": ["Claro que sou legal. Sou um sapo. 🐸🔥", "Você tem bom gosto. 😌"],
            "humor": ["Por que o sapo atravessou a rua? Pra fugir do modo claro. 😂", "Piadas? Só se tiver insetos. 🦟"],
            "weather": ["Chuva? Ótimo pra mim. Você que lute. 🌧️", "Sol? SPF 1000 no lodo. ☀️🐸"],
            "help": ["Ajuda? Só se for urgente. 🐸🔧", "Frog responde... se quiser. 😅"],
            "unknown": ["Não entendi. Mas também não tentei muito. 😴", "Repete aí, mas com emoção. 🐸"]
        }

        respostas = respostas_claro if self.modo == "claro" else respostas_noturno
        return random.choice(respostas.get(intent, respostas["unknown"]))