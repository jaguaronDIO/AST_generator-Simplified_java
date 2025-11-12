from nodes import *
from PrettyPrint import PrettyPrintTree

decl = Decl(Type("int"), IDENT("myval"))

pt = PrettyPrintTree(get_children=lambda x: x.get_children(), get_val=lambda x: str(x))
pt(decl)