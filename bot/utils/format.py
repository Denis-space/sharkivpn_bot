def escape(text: str | None) -> str:
    if text is None:
        return ""
    return (
        text.replace("\\", "\\\\")
            .replace("_", "\\_")
            .replace("*", "\\*")
            .replace("[", "\\[")
            .replace("`", "\\`")
            .replace("(", "\\(")
            .replace(")", "\\)")
    )


def bold(s: str) -> str:
    return f"*{escape(s)}*"


def code(s: str) -> str:
    return f"`{escape(s)}`"


def section(title: str) -> str:
    return f"──── {bold(title)} ────\n\n"
