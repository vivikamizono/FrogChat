import re

class Token:
    def __init__(self, type_, value):
        self.type = type_
        self.value = value

    def __repr__(self):
        return f"Token({self.type}, {repr(self.value)})"

class Lexer:
    def __init__(self, code):
        self.code = code
        self.tokens = []

    def tokenize(self):
        lines = self.code.splitlines()
        for line in lines:
            self.tokenize_line(line)
        return self.tokens

    def tokenize_line(self, line):
        # Expressão regular para identificar remetente e mensagem
        match = re.match(r"(\w+):\s*(.+)", line)
        if match:
            sender = match.group(1)
            message = match.group(2)

            self.tokens.append(Token("SENDER", sender))
            self.tokens.append(Token("MESSAGE", message))
        else:
            # Caso a linha não siga o padrão esperado
            self.tokens.append(Token("UNKNOWN", line))