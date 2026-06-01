class Token:
    def __init__(self, type_, value):
        self.type = type_
        self.value = value

    def __repr__(self):
        return f"Token({self.type}, {self.value})"


class Lexer:
    def __init__(self, text):
        self.text = text
        self.pos = 0

    def tokenize(self):
        tokens = []
        while self.pos < len(self.text):
            char = self.text[self.pos]

            if char.isspace():
                self.pos += 1
                continue

            if char.isdigit() or (char == '.' and self.pos + 1 < len(self.text) and self.text[self.pos + 1].isdigit()):
                num = ""
                while self.pos < len(self.text) and (self.text[self.pos].isdigit() or self.text[self.pos] == '.'):
                    num += self.text[self.pos]
                    self.pos += 1
                tokens.append(Token("NUMBER", float(num)))
                continue

            if char in "+-*/^":
                tokens.append(Token("OP", char))
            elif char == "(":
                tokens.append(Token("LPAREN", char))
            elif char == ")":
                tokens.append(Token("RPAREN", char))
            else:
                raise ValueError(f"Unknown character: {char}")

            self.pos += 1

        tokens.append(Token("EOF", None))
        return tokens


class Parser:
    def __init__(self, tokens):
        self.tokens = tokens
        self.pos = 0

    def current(self):
        return self.tokens[self.pos]

    def eat(self, type_):
        if self.current().type == type_:
            token = self.current()
            self.pos += 1
            return token
        raise SyntaxError(f"Expected {type_} but got {self.current().type}")

    def parse(self):
        result = self.expr()
        self.eat("EOF")
        return result

    def expr(self):
        result = self.term()
        while self.current().type == "OP" and self.current().value in "+-":
            op = self.eat("OP").value
            right = self.term()
            if op == "+":
                result += right
            else:
                result -= right
        return result

    def term(self):
        result = self.factor()
        while self.current().type == "OP" and self.current().value in "*/":
            op = self.eat("OP").value
            right = self.factor()
            if op == "*":
                result *= right
            else:
                result /= right
        return result

    def factor(self):
        token = self.current()

        if token.type == "NUMBER":
            self.eat("NUMBER")
            if self.current().type == "OP" and self.current().value == "^":
                self.eat("OP")
                exp = self.factor()
                return token.value ** exp
            return token.value

        if token.type == "LPAREN":
            self.eat("LPAREN")
            result = self.expr()
            self.eat("RPAREN")
            return result

        if token.type == "OP" and token.value == "-":
            self.eat("OP")
            return -self.factor()

        raise SyntaxError(f"Unexpected token: {token}")


def evaluate(expression):
    lexer = Lexer(expression)
    tokens = lexer.tokenize()
    parser = Parser(tokens)
    return parser.parse()


def main():
    print("=== Expression Parser ===")
    print("Supports: + - * / ^ and brackets")
    print("Type 'exit' to quit\n")

    while True:
        expr = input("Enter expression: ").strip()
        if expr.lower() == "exit":
            print("Goodbye!")
            break
        try:
            result = evaluate(expr)
            if result == int(result):
                print(f"= {int(result)}\n")
            else:
                print(f"= {result}\n")
        except Exception as e:
            print(f"Error: {e}\n")


if __name__ == "__main__":
    main()