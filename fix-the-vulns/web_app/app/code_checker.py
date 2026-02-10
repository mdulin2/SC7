from challenges.loader import challenge_loader
import ast
import re


class RejectedError(Exception):
    def __init__(self, message, value=None):
        self.message = message
        self.value = value
        super().__init__(self.message)  # Pass the message to the base Exception class


def reject_if_func_name_or_call(node, fn):
    if isinstance(node, ast.Call):
        if isinstance(node.func, ast.Name) and node.func.id == fn:
            raise RejectedError('Function is prohibited!')
    elif hasattr(node, 'value') and isinstance(node.value, ast.Call) and \
            isinstance(node.value.func, ast.Name) and node.value.func.id == fn:
        raise RejectedError('Function is prohibited!')
    elif hasattr(node, 'value') and isinstance(node.value, ast.Name) and node.value.id == fn:
        raise RejectedError('Function is prohibited!')


class ImportRemover(ast.NodeTransformer):
    def visit_Import(self, node):
        raise RejectedError('Imports are prohibited!')

    def visit_ImportFrom(self, node):
        raise RejectedError('Imports are prohibited!')

    def visit_Call(self, node):
        reject_if_func_name_or_call(node, '__import__')
        return self.generic_visit(node)

    def visit_Expr(self, node):
        reject_if_func_name_or_call(node, '__import__')
        return self.generic_visit(node)

    def visit_Assign(self, node):
        reject_if_func_name_or_call(node, '__import__')
        return self.generic_visit(node)


class RemoveFileOpens(ast.NodeTransformer):
    def visit_Call(self, node):
        reject_if_func_name_or_call(node, 'open')
        return self.generic_visit(node)

    def visit_Expr(self, node):
        reject_if_func_name_or_call(node, 'open')
        return self.generic_visit(node)

    def visit_Assign(self, node):
        reject_if_func_name_or_call(node, 'open')
        return self.generic_visit(node)


class RemoveEvalTransformer(ast.NodeTransformer):
    def visit_Call(self, node):
        reject_if_func_name_or_call(node, 'eval')
        return self.generic_visit(node)


class RemoveShenanigans(ast.NodeTransformer):
    def visit_Attribute(self, node):
        if node.attr.startswith('__'):
            raise RejectedError('Shenanigans are prohibited!')
        return self.generic_visit(node)

    def visit_Call(self, node):
        banned_funcs = ['getattr', 'setattr', 'delattr', 'open']
        for fn in banned_funcs:
            reject_if_func_name_or_call(node, fn)
        return self.generic_visit(node)

    def visit_Expr(self, node):
        banned_funcs = ['getattr', 'setattr', 'delattr', 'open']
        for fn in banned_funcs:
            reject_if_func_name_or_call(node, fn)

        return self.generic_visit(node)


def validate_submitted_snippet(snippet, indent=1):
    code = snippet or ""

    # If the code snippets is indented, need to add a prefix so that we have a valid AST
    for x in range(indent):
        # Assumes we're using four spaces for indent
        code = (x * "    ") + "if True:\n" + code

    if snippet is None:
        return 'Limit your changes to the highlighted portion!'

    try:
        tree = ast.parse(code)
    except SyntaxError as ex:
        return 'Check your code for syntax errors!'
    except Exception as ex:
        print(ex)
        return 'Something happened while parsing your code... Try resetting?'

    if len(tree.body) > 1:
        return 'Limit your changes to the same block, please!'

    try:
        new_tree = ImportRemover().visit(tree)
    except RejectedError:
        return "Imports are disallowed! Please do not attack the code editing platform."

    try:
        new_tree = RemoveFileOpens().visit(new_tree)
    except RejectedError:
        return "File opens are disallowed! Please do not attack the code editing platform."

    try:
        new_tree = RemoveEvalTransformer().visit(new_tree)
    except RejectedError:
        return "Evals are disallowed! Please do not attack the code editing platform."

    try:
        new_tree = RemoveShenanigans().visit(new_tree)
    except RejectedError:
        return "What kind of shenanigans are you up to?"

    return False


def compare_submission_with_original_and_extract(chal_id, code):
    original_code = challenge_loader.source_code[chal_id]
    original_lines = original_code.split('\n')
    begin_edit, end_edit = challenge_loader.get_editable_range(chal_id)

    original_beginning = "\n".join(original_lines[:begin_edit])
    original_ending = "\n".join(original_lines[len(original_lines) - end_edit:])

    pattern = re.escape(original_beginning) + r"(.*)" + re.escape(original_ending)
    match = re.search(pattern, code, flags=re.DOTALL)

    extracted_snippet = None
    if match:
        extracted_snippet = match.group(1)

    return extracted_snippet, original_beginning, original_ending
