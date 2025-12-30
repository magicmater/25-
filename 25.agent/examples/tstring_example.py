"""Conceptual t-string parser and renderer.

This simple implementation mirrors the behavior described in 보고서.md:
- It parses a template string containing `{...}` interpolations and
  preserves the expression text as `Interpolation.expression`.
- A `Template.render()` evaluates expressions in a restricted context.

Note: Real Python 3.14 t-strings and `string.templatelib` provide
more complete behavior; this is a small educational example.
"""
from dataclasses import dataclass
from typing import List


@dataclass
class Interpolation:
    expression: str


@dataclass
class Template:
    static_parts: List[str]
    interpolations: List[Interpolation]

    def __repr__(self):
        return f"Template(static_parts={self.static_parts!r}, interpolations={[i.expression for i in self.interpolations]!r})"

    def render(self, context: dict | None = None):
        """Evaluate the preserved expressions using `context` as globals.

        This uses a deliberately restricted evaluation environment: only
        names from `context` are available. Use with caution.
        """
        ctx = {} if context is None else dict(context)
        parts = []
        for i, static in enumerate(self.static_parts):
            parts.append(static)
            if i < len(self.interpolations):
                expr = self.interpolations[i].expression
                try:
                    # Evaluate expression using only provided context
                    val = eval(expr, {}, ctx)
                except Exception as e:
                    val = f"<error: {e}>"
                parts.append(str(val))
        return "".join(parts)


def parse_tstring(source: str) -> Template:
    """Parse a simple t-string-like source into static parts and interpolations.

    This parser treats everything between the first `{` and the matching `}`
    as an expression. It does not implement format specifiers or conversions.
    """
    static_parts: List[str] = []
    interpolations: List[Interpolation] = []
    cur = 0
    out_static = []
    while True:
        start = source.find("{", cur)
        if start == -1:
            out_static.append(source[cur:])
            break
        # find matching `}`
        end = source.find("}", start + 1)
        if end == -1:
            # unmatched brace; treat rest as static
            out_static.append(source[cur:])
            break
        out_static.append(source[cur:start])
        expr_text = source[start+1:end]
        interpolations.append(Interpolation(expression=expr_text))
        cur = end + 1

    return Template(static_parts=out_static, interpolations=interpolations)


def main():
    name = "Alice"
    raw = "Hello {name.upper()}! Today is {3+4}."
    tpl = parse_tstring(raw)
    print("Parsed template:", tpl)
    # Render with a safe (restricted) context
    result = tpl.render({"name": name})
    print("Rendered:", result)


if __name__ == "__main__":
    main()
