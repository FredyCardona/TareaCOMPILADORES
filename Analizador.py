import re

# Palabras reservadas del lenguaje
RESERVADAS = {
    "if": "IF",
    "else": "ELSE",
    "while": "WHILE",
    "for": "FOR",
    "int": "INT",
    "float": "FLOAT",
    "return": "RETURN",
    "void": "VOID"
}

# Operadores
OPERADORES = {
    "+": "SUMA",
    "-": "RESTA",
    "*": "MULT",
    "/": "DIV",
    "=": "ASIGN",
    "==": "IGUAL",
    "!=": "DIF",
    "<": "MENOR",
    ">": "MAYOR",
    "<=": "MENOR_IGUAL",
    ">=": "MAYOR_IGUAL"
}

# Delimitadores
DELIMITADORES = {
    ";": "PUNTO_COMA",
    ",": "COMA",
    "(": "PAR_ABRE",
    ")": "PAR_CIERRA",
    "{": "LLAVE_ABRE",
    "}": "LLAVE_CIERRA"
}


def eliminar_comentarios(codigo):
    codigo = re.sub(r"//.*", "", codigo)
    codigo = re.sub(r"/\*[\s\S]*?\*/", "", codigo)
    return codigo


def obtener_tokens(codigo):
    patron = r"\d+\.\d+|\d+|==|!=|<=|>=|[a-zA-Z_]\w*|[+\-*/=<>;(),{}]"
    return re.findall(patron, codigo)


def clasificar_token(token):
    if token in RESERVADAS:
        return RESERVADAS[token]
    elif token in OPERADORES:
        return OPERADORES[token]
    elif token in DELIMITADORES:
        return DELIMITADORES[token]
    elif re.match(r"\d+\.\d+", token):
        return "REAL"
    elif re.match(r"\d+", token):
        return "ENTERO"
    elif re.match(r"[a-zA-Z_]\w*", token):
        return "IDENTIFICADOR"
    else:
        return "DESCONOCIDO"


def analizador_lexico(codigo):
    codigo = eliminar_comentarios(codigo)
    tokens = obtener_tokens(codigo)

    tabla = []
    for token in tokens:
        tabla.append((token, clasificar_token(token)))

    return tabla


# Programa principal
if __name__ == "__main__":
    print("Ingrese el código a analizar (finalice con una línea vacía):\n")

    lineas = []
    while True:
        linea = input()
        if linea == "":
            break
        lineas.append(linea)

    codigo = "\n".join(lineas)

    resultado = analizador_lexico(codigo)

    print("\nTabla Lexema → Token\n")
    print("{:<15} {}".format("Lexema", "Token"))
    print("-" * 30)

    for lexema, token in resultado:
        print("{:<15} {}".format(lexema, token))