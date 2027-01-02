# flags: --preview
# Keep the parentheses when `# fmt: skip` or `# fmt: off` hides what they are for
scripts = [
    (
        "name",
        "https://example.com/script.js",  # fmt: skip
    )
]
one_tuple = {
    (
        name,  # fmt: skip
    )
}
generators = [
    (
        x
        for x in  y  # fmt: skip
    )
]
value = mapping[
    (
        x
        for x in  y  # fmt: skip
    )
]
foo(*[
    (
        # fmt: off
        1,  2,
        3,  4,
        # fmt: on
    )
])
nested = [[
    (
        a,
        b  # fmt: skip
    )
]]


def f():
    values = [
        (
            yield  # fmt: skip
        )
    ]
