#TODO déterminer si IDENT doit être une classe

class Feuille():
    def __init__(self, value):
        self.value = value
    def __str__(self):
        return str(self.value)

    def get_children(self):
        return []


class IDENT():
    def __init__(self, value: str):
        print("Ident created:", value)
        self.value = value

    def __str__(self):
        return self.value

    def get_children(self):
        return []

class Type():
    def __init__(self, value: str|IDENT):
        if type(value) == str:
            if value not in ["boolean", "int"]:
                raise Exception("[TypeClassConstructor] Unexpected value for type:", value)
        self.value = value

    def __str__(self):
        return str(self.value)

    def get_children(self):
        return []


class Params():
    def __init__(self, type: Type, ident: IDENT, params: 'Params' = None):
        self.type = type
        self.ident = ident
        self.params = params

    def __str__(self):
        return "Params"

    def get_children(self):
        return [self.type, self.ident, self.params] if self.params else [self.type, self.ident]

class Declaration():
    def __str__(self):
        return "Declaration"
    pass

class VarDeclaration(Declaration):
    def __init__(self, type: Type, name: IDENT):
        self.type = type
        self.name = name

    def get_children(self):
        return [self.type, self.name]

class ConstructorDeclaration(Declaration):
    def __init__(self, constructor: 'Constructor'):
        self.constructor = constructor

    def get_children(self):
        return [self.constructor]

class MethodDeclaration(Declaration):
    def __init__(self, method: 'Method'):
        self.method = method

    def get_children(self):
        return [self.method]

class Expression():
    def __init__(self):
        return

    def __str__(self):
        return "Expression"

    def get_children(self):
        return []

class Assign():
    def __init__(self, type: Type, name: IDENT, value: Expression):
        self.type = type
        self.name = name
        self.value = value

    def __str__(self):
        return "Assign"

    def get_children(self):
        return [self.type, self.name, self.value]

class Statement():
    def __str__(self):
        return "Statement"

    def get_children(self):
        return []

class EmptyStatement(Statement):
    def __str__(self):
        return "Statement"

    def get_children(self):
        return []

class ExpressionStatement(Statement):
    def __init__(self, components=None, statement: 'Statement' = None):
        if components is None:
            components = []
        self.components = components
        self.next_statement = statement

    def __str__(self):
        return "Statement"

    def get_children(self):
        return [self.components, self.next_statement]

class Return():
    def __init__(self, statement: Statement|None = None):
        self.statement = statement

    def __str__(self):
        return "Return"

    def get_children(self):
        return [self.statement] if self.statement else []

class Method():
    def __init__(self, type: str|Type, name: IDENT, params: Params|None, statements: list[Statement]|None):
        self.type = type
        self.name = name
        self.params = params
        self.statements = statements

    def __str__(self):
        return "Method"

    def get_children(self):
        # TODO déterminer si 'void' doit faire partie des feuilles
        if type(self.type) == Type:
            result = [self.type, self.name]
        else:
            result = [Feuille(self.type), self.name]
        if self.params:
            result.append(self.params)
        if self.statements:
            result += self.statements
        return result

class Constructor():
    def __init__(self, name: IDENT, params: Params|None, statements: list[Statement]|None):
        self.name = name
        self.params = params
        self.statements = statements

    def __str__(self):
        return "Constructeur"

    def get_children(self):
        result = [self.name]
        if self.params:
            result.append(self.params)
        if self.statements:
            result += self.statements
        return result

class Class():
    def __init__(self, name: IDENT, extends: IDENT = None, declarations: list[Declaration] = None):
        self.name = name
        self.extends = extends
        self.declarations = declarations

    def __str__(self):
        return "Class"

    def get_children(self):
        result = [self.name]
        if self.extends:
            result.append(self.extends)
        if self.declarations:
            result += self.declarations
        return result

class Class_main():
    def __init__(self, ident_name: IDENT, ident_extends: IDENT, declarations: list[Declaration]):
        self.ident_name = ident_name
        self.ident_extends = ident_extends
        self.declarations = declarations

class File():
    def __init__(self, classes: list[Class], class_main: Class_main):
        self.classes = classes
        self.class_main = class_main



