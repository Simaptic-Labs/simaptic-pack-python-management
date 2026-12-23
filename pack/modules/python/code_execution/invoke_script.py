from simaptic.server.core.module_context import ModuleContext
from simaptic.server.core.module_models import ModuleResult


class Module:
    @staticmethod
    def generate(context: ModuleContext) -> ModuleResult:
        script_end = "\nmain(None,"

        if context.params["File"]:
            encoded_script = context.params["File"].get_base64_file()
            script_end += f" None, '{encoded_script}'"
        elif context.params["ScriptUrl"]:
            script_end += f" '{context.params['ScriptUrl']}'"

        if context.params.get("FunctionCommand"):
            script_end += f", '{context.params['FunctionCommand']}'"

        script_end += ")"  # Ensure we close the parentheses here

        return context.finish(script_end)
