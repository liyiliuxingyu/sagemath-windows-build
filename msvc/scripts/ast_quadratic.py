import ast
p = r'D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\src\sage\rings\number_field\number_field.py'
src = open(p, encoding='utf-8').read()
tree = ast.parse(src)
for node in ast.walk(tree):
    if isinstance(node, ast.FunctionDef) and node.name == 'QuadraticField':
        print('def line', node.lineno, 'end', node.end_lineno)
        body = src.splitlines()[node.lineno-1:node.end_lineno]
        # print non-docstring body: find first line after docstring
        import ast as A
        fn = node
        for stmt in fn.body:
            if isinstance(stmt, A.Expr) and isinstance(stmt.value, A.Constant) and isinstance(stmt.value.value, str):
                print('docstring ends at line', stmt.end_lineno)
                start = stmt.end_lineno
                break
        else:
            start = node.lineno
        for i in range(start, node.end_lineno):
            print(i+1, ':', body[i - (node.lineno-1)])