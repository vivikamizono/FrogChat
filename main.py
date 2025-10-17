from lexer import Lexer
from parser import Parser

with open("c:/Users/vivik/Documents/chatbot/examples/sample.chat", encoding="utf-8") as f:
    code = f.read()

lexer = Lexer(code)
tokens = lexer.tokenize()

parser = Parser(tokens)
responses = parser.parse()

for sender, message in responses:
    print(f"{sender}: {message}")